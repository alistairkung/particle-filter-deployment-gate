"""Independent reconstruction. Only the sealed, already completed inventory is eligible."""

import argparse
from collections import Counter
from dataclasses import asdict
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import fmean, variance
import subprocess

import numpy as np

from simulator.config import SECOND
from simulator.replay import replay_prefix, run_future
from simulator.workload import admissions, primitive_tape
from telemetry_sufficiency import methods
from telemetry_sufficiency.plant import CONFIG

BASE = Path(__file__).resolve().parents[1]
ARCHIVE = BASE / "evaluation"
FREEZE = "898eb0f979a9d29886d598172c2059b3ada62527d4bd73c590eb017c796759db"
SOURCE = "a7b09f2c1bba06afc1f43e32e509f3ca3ff808a5"
ARCHIVE_COMMIT = "bc9c057bdfd879fb31357cb5e3443f0df6505de8"
NAMESPACE = "aims5701-pf-27-d2-v1"
CONDITIONS = {"A": "reference", "B": "contention", "C": "publisher"}
KEYS = tuple(f"{z}{i:03}" for z in "ABC" for i in range(100))
ACTIONS = ("hold", "promote")
HALVES = {"full": "120", "ablated": "120", "half-life-60": "60", "half-life-240": "240"}
METHODS = ("prior", "age", "current", "history", *HALVES)
CONTRASTS = {"primary": "history", "ablation": "ablated"}


def require(ok, context):
    if not ok:
        raise ValueError(f"Verification failed at {context}")


def digest(value):
    data = json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":"))
    return sha256(data.encode()).hexdigest()


def read(path):
    obj = json.loads(path.read_bytes())
    require(obj["sha256"] == digest(obj["payload"]), path)
    return obj["payload"]


def load_archive():
    """Check both seals and the joined receipt before inspecting metrics or replaying."""
    freeze = BASE / "freeze.json"
    require(sha256(freeze.read_bytes()).hexdigest() == FREEZE, "freeze")
    record = read(freeze)
    manifest = read(ARCHIVE / "manifest.json")
    require(
        manifest["panel"] == "independent" and manifest["freeze"] == FREEZE, "release"
    )
    require(manifest["snapshot"] == record["snapshot"], "source and dependencies")
    root = BASE.parents[2]
    # Anchor all stage receipts, scores and bootstrap samples to the raw commit,
    # including files which are not transitive inputs of the two per-root seals.
    scope = str(ARCHIVE.relative_to(root))
    original_files = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", ARCHIVE_COMMIT, "--", scope],
        cwd=root,
        text=True,
    ).splitlines()
    current_files = sorted(
        str(path.relative_to(root)) for path in ARCHIVE.rglob("*.json")
    )
    require(sorted(original_files) == current_files, "archive membership")
    subprocess.run(
        ["git", "diff", "--exit-code", "--quiet", ARCHIVE_COMMIT, "--", scope],
        cwd=root,
        check=True,
    )
    for name, expected in record["snapshot"]["source"].items():
        original = subprocess.check_output(
            ["git", "show", f"{SOURCE}:{name}"], cwd=root
        )
        require(
            sha256(original).hexdigest() == expected
            and original == (root / name).read_bytes(),
            name,
        )
    require([s["key"] for s in manifest["inventory"]] == list(KEYS), "population")
    receipt = read(ARCHIVE / "verified.json")
    require(receipt["roots"] == 300, "incomplete verification")
    binding = digest(manifest)
    stages = {}
    for name in ("predictions", "outcomes"):
        seal = read(ARCHIVE / f"{name}.json")
        files = sorted((ARCHIVE / name).glob("*.json"))
        require([p.stem for p in files] == sorted(seal["roots"]) == list(KEYS), name)
        require(seal["binding"] == binding and digest(seal) == receipt[name], name)
        stages[name] = {}
        for path in files:
            obj = read(path)
            require(obj["key"] == path.stem and obj["binding"] == binding, path)
            require(digest(obj["data"]) == seal["roots"][path.stem], path)
            stages[name][path.stem] = obj["data"]
        binding = receipt[name]
    return manifest, stages, receipt


def endpoint(writes):
    windows = [dict(eligible=0, misses=0) for _ in range(4)]
    for write in writes:
        deadline = write.arrival + 250_000_000
        if not write.eligible or write.arrival <= 0 or deadline > 120 * SECOND:
            continue
        index = next(i for i in range(4) if deadline <= (i + 1) * 30 * SECOND)
        windows[index]["eligible"] += 1
        windows[index]["misses"] += int(write.commit is None or write.commit > deadline)
    return windows, int(any(20 * w["misses"] > w["eligible"] for w in windows))


def replay(key, history, truth):
    """Use only the two original tapes of this sealed slot, in reverse branch order."""
    require(key in KEYS, "outside sealed inventory")
    condition = CONDITIONS[key[0]]
    root = (NAMESPACE, condition, int(key[1:]))

    def tape(phase):
        return primitive_tape(
            CONFIG,
            root,
            phase,
            reference_rate=3.5,
            extra_rate=2 if key[0] == "B" else 0,
            extra_after_ns=-30 * SECOND if phase == "prefix" else None,
        )

    prefix, future = tape("prefix"), tape("future")
    require(digest(prefix) == truth["prefix_digest"], key)
    for action, share in (("promote", 0.60), ("hold", 0.25)):
        model, observed = replay_prefix(
            CONFIG,
            prefix,
            0.25,
            ack_change=(-30 * SECOND, 50) if key[0] == "C" else None,
        )
        require([asdict(r) for r in observed] == history, key)
        visits = [v for v in model.db.visits if v[-1] > 0]
        work = sum(end - max(0, start) for *_, start, end in visits)
        require(work / SECOND == truth["work_s"], key)
        cut = dict(
            physical_digest=model.physical_digest(with_routes=True),
            ack_ms=model.c.ack_ms,
            ack_due=model.ack_due,
            reference_per_s=CONFIG.reference,
            extra_per_s=CONFIG.extra if key[0] == "B" else 0.0,
            share=0.25,
            eligible=[w.eligible for w in model.writes.values()],
            outstanding=visits,
        )
        run_future(model, future, share)
        require(model.env.now == 120 * SECOND, key)
        windows, breach = endpoint(model.writes.values())
        expected = dict(
            cut_digest=digest(cut),
            future_digest=digest(future),
            admissions_digest=digest(
                admissions(prefix, 0.25, CONFIG) + admissions(future, share, CONFIG)
            ),
            windows=windows,
            breach=breach,
        )
        require(expected == truth["branches"][action], (key, action))


def risks(cells):
    keys = ("neither", "hold_only", "promote_only", "both")
    require(all(type(cells[k]) is int and cells[k] >= 0 for k in keys), "invalid cell")
    require(sum(cells[k] for k in keys) == 256, "pair count")
    return (
        (cells["hold_only"] + cells["both"]) / 256,
        (cells["promote_only"] + cells["both"]) / 256,
        (cells["promote_only"] - cells["hold_only"]) / 256,
    )


def direction(interval, var):
    if var <= 0:
        return "degenerate"
    if interval[0] > 0:
        return "favours full PF"
    if interval[1] < 0:
        return "favours comparator"
    return "inconclusive"


def close(x, y, where):
    require(math.isclose(x, y, abs_tol=1e-12, rel_tol=0), where)


def direct_estimates(level, history, fit):
    """Use locked public features but evaluate the linear predictors separately."""
    raw = methods.features(history, level)
    require(list(raw) == fit["features"], level)
    x = [
        (value if value is not None else median) - mean
        for value, median, mean in zip(
            raw.values(), fit["medians"], fit["means"], strict=True
        )
    ]
    x = [v / scale for v, scale in zip(x, fit["scales"], strict=True)]
    outputs = {}
    for key in (*ACTIONS, "condition", "unfinished"):
        law = fit["fits"][key]
        value = law["intercept"]
        if law["kind"] != "constant":
            if key == "condition":
                logits = [
                    b + math.sumprod(x, col)
                    for b, col in zip(value, zip(*law["coef"]), strict=True)
                ]
                unscaled = [math.exp(t - max(logits)) for t in logits]
                value = [v / math.fsum(unscaled) for v in unscaled]
            else:
                score = value + math.sumprod(x, law["coef"])
                value = 1 / (1 + math.exp(-score)) if key in ACTIONS else max(0, score)
        outputs[key] = value
    return outputs


def check_forecasts(row, model):
    estimates = row["predictions"]
    require(set(estimates) == set(METHODS), "predictor inventory")
    for method, p in estimates.items():
        if method in HALVES:
            hold, promote, increment = risks(p["cells"])
            cut = row["traces"][HALVES[method]][-1]
            regime = cut["regime_probabilities"]
            work = cut["mean_work_s"]
            if method == "ablated":
                work = sum(
                    prob * fmean(model["work"][z]) / SECOND
                    for z, prob in zip("ABC", regime, strict=True)
                )
        else:
            fit = direct_estimates(method, row["history"], model["direct"][method])
            hold, promote = fit["hold"], fit["promote"]
            increment = promote - hold
            regime, work = fit["condition"], fit["unfinished"]
        for name, value in zip(
            ("hold", "promote", "increment", "mean_work_s"),
            (hold, promote, increment, work),
            strict=True,
        ):
            close(value, p[name], method)
        for x, y in zip(regime, p["regime_probabilities"], strict=True):
            close(x, y, method)
        close(sum(regime), 1, method)
        require(0 <= hold <= 1 and 0 <= promote <= 1 and work >= 0, method)


def entropy(name):
    return int(sha256(name.encode()).hexdigest(), 16)


def reconstruct(manifest, stages, receipt, model, verify_replay):
    allocation = np.random.PCG64(entropy(NAMESPACE + "/independent/allocation"))
    draws = allocation.random_raw(600).tolist()
    require(len(set(draws)) == 600, "master draws")
    rows = []
    tapes = set()
    for index, key in enumerate(KEYS):
        row = stages["predictions"][key]["row"]
        truth = stages["outcomes"][key]
        slot = dict(
            key=key, draws=dict(filter=draws[2 * index], forecast=draws[2 * index + 1])
        )
        require(row["slot"] == manifest["inventory"][index] == slot, key)
        if verify_replay:
            replay(key, row["history"], truth)
        check_forecasts(row, model)
        branches = truth["branches"]
        tapes.update([truth["prefix_digest"], branches["hold"]["future_digest"]])
        for name in ("cut_digest", "future_digest"):
            require(branches["hold"][name] == branches["promote"][name], key)
        labels = {}
        for action, branch in branches.items():
            windows = branch["windows"]
            require(
                len(windows) == 4
                and all(0 <= w["misses"] <= w["eligible"] for w in windows),
                key,
            )
            labels[action] = int(any(w["misses"] * 20 > w["eligible"] for w in windows))
            require(labels[action] == branch["breach"], key)
        rows.append(
            dict(
                key=key,
                regime=key[0],
                work_s=truth["work_s"],
                pending=row["history"][-1]["pending_count"],
                predictions=row["predictions"],
                **labels,
            )
        )
    require(len(tapes) == 600 and digest(rows) == receipt["rows"], "joined evidence")
    return rows


def backlog_group(group, band):
    if band == "all":
        return group
    return [r for r in group if band == ("low" if r["pending"] <= 15 else "high")]


def check_calibration(group, method, cells):
    occupied = 0
    for band in ("all", "low", "high", "unavailable"):
        subset = backlog_group(group, band)
        for action in ACTIONS:
            bins = [[] for _ in range(10)]
            for r in subset:
                prob = r["predictions"][method][action]
                bins[min(9, int(prob * 10))].append((prob, r[action]))
            for bucket, record in zip(bins, cells[band][action], strict=True):
                require(record["n"] == len(bucket), "calibration size")
                if bucket:
                    occupied += 1
                    close(
                        fmean(pair[0] for pair in bucket),
                        record["prediction"],
                        "calibration probability",
                    )
                    close(
                        fmean(pair[1] for pair in bucket),
                        record["event_fraction"],
                        "calibration fraction",
                    )
                else:
                    require(
                        record["prediction"] is record["event_fraction"] is None,
                        "empty bin",
                    )
    return occupied


def increment_error(row, method):
    p = row["predictions"][method]
    return ((p["promote"] - p["hold"]) - (row["promote"] - row["hold"])) ** 2


def score_method(group, method, saved):
    confusion = np.zeros((3, 3), dtype=int)
    nominal = np.zeros((2, 2), dtype=int)
    losses = []
    for row in group:
        p = row["predictions"][method]
        z = "ABC".index(row["regime"])
        probs = p["regime_probabilities"]
        confusion[z, np.argmax(probs)] += 1
        if z < 2:
            nominal[z, np.argmax(probs[:2])] += 1
        losses.append(
            [
                *((p[a] - row[a]) ** 2 for a in ACTIONS),
                increment_error(row, method),
                sum((v - int(i == z)) ** 2 for i, v in enumerate(probs)),
                (row["work_s"] - p["mean_work_s"]) ** 2,
            ]
        )
    names = (
        "hold_brier",
        "promote_brier",
        "increment_mse",
        "regime_brier",
        "posterior_work_rmse_s",
    )
    for k, values in zip(names, zip(*losses), strict=True):
        value = fmean(values)
        close(math.sqrt(value) if k == names[-1] else value, saved[k], (method, k))
    require(
        confusion.tolist() == saved["confusion"]
        and nominal.tolist() == saved["nominal_confusion"],
        method,
    )
    close(confusion.trace() / len(group), saved["accuracy"], method)
    if nominal.sum():
        close(nominal.trace() / nominal.sum(), saved["nominal_accuracy"], method)
    else:
        require(saved["nominal_accuracy"] is None, method)
    return check_calibration(group, method, saved["calibration"])


def check_populations(rows, summary, model):
    occupied = 0
    groups = {z: [r for r in rows if r["regime"] == z] for z in "ABC"}
    for name, group in {**groups, "all": rows}.items():
        pop = summary["populations"][name]
        require(pop["n"] == len(group), name)
        pairs = Counter(f"{r['hold']}{r['promote']}" for r in group)
        require(pairs == Counter(pop["outcomes"]), name)
        errors = [
            (r["work_s"] - fmean(model["work"][r["regime"]]) / SECOND) ** 2
            for r in group
        ]
        close(math.sqrt(fmean(errors)), pop["regime_mean_rmse_s"], name)
        for method in METHODS:
            occupied += score_method(group, method, pop["models"][method])
        for band, stats in summary["forecast_reconstruction"][name].items():
            subset = backlog_group(group, band)
            for method in HALVES:
                count = sum(
                    r["predictions"][method]["cells"]["fallbacks"] for r in subset
                )
                require(
                    stats[method] == dict(pairs=len(subset) * 256, fallbacks=count),
                    name,
                )
    return groups, occupied


def check_bootstrap(groups, summary, manifest):
    """Convert resampled indices to multiplicities and apply to paired loss vectors."""
    saved = read(ARCHIVE / "bootstrap.json")
    audit = read(ARCHIVE / "bootstrap-audit.json")
    streams = {}
    for purpose, record in (("bootstrap", saved), ("bootstrap-audit", audit)):
        seed = entropy(f"{NAMESPACE}/independent/{purpose}")
        require(seed == record["seed"], purpose)
        if purpose == "bootstrap":
            require(seed == manifest["bootstrap"], purpose)
        rng = np.random.Generator(np.random.PCG64(seed))
        weighted = np.zeros((10000, 2))
        counter = sha256()
        for z in "ABC":
            indices = rng.integers(0, 100, size=(10000, 100))
            counter.update(indices.astype("<i8").tobytes())
            frequencies = np.array([np.bincount(i, minlength=100) for i in indices])
            deltas = [
                [
                    increment_error(row, m) - increment_error(row, "full")
                    for m in CONTRASTS.values()
                ]
                for row in groups[z]
            ]
            weighted += frequencies @ np.array(deltas) / 300
        streams[purpose] = counter.hexdigest()
        for col, (name, method) in enumerate(CONTRASTS.items()):
            draws = weighted[:, col]
            if purpose == "bootstrap":
                require(
                    np.allclose(draws, saved["draws"][name], rtol=0, atol=1e-12), name
                )
                diffs = [
                    [
                        increment_error(r, method) - increment_error(r, "full")
                        for r in group
                    ]
                    for group in groups.values()
                ]
                var = sum(variance(v) / len(v) for v in diffs) / 9
                comparison = summary[name]
                close(var, comparison["variance"], name)
                close(fmean(map(fmean, diffs)), comparison["gain"], name)
                interval = comparison["interval"]
                close(
                    (interval[1] - interval[0]) / 2,
                    comparison["achieved_half_width"],
                    name,
                )
                require(direction(interval, var) == comparison["interpretation"], name)
            else:
                interval = record["intervals"][name]
            bounds = np.percentile(draws, [2.5, 97.5], method="linear")
            require(np.allclose(interval, bounds, rtol=0, atol=1e-12), purpose)
    require(len(set(streams.values())) == 2, "overlapping bootstrap draws")
    return streams


def check_subkeys(manifest):
    words = np.empty(300 * (2048 * 12 + 256), dtype="<u8")
    offset = 0
    for slot in manifest["inventory"]:
        seeds = slot["draws"]
        for i in range(2048):
            seed = entropy(f"{seeds['filter']}/pf/propagate/{i}")
            words[offset : offset + 12] = np.random.PCG64(seed).random_raw(12)
            offset += 12
        for i in range(256):
            seed = entropy(f"{seeds['forecast']}/pf-forecast/future/{i}")
            words[offset] = np.random.PCG64(seed).random_raw()
            offset += 1
    stream = read(ARCHIVE / "streams.json")
    require(offset == stream["unique_physical_keys"] == 7449600, "physical key count")
    require(
        sha256(words.tobytes()).hexdigest() == stream["ordered_keys_sha256"],
        "physical keys",
    )
    words.sort()
    require(np.all(words[1:] != words[:-1]), "duplicate simulation key")
    return offset


def trajectory_checks(stages):
    diagnostics = {}
    for h in ("60", "120", "240"):
        for z in "ABC":
            ancestors = []
            ess = []
            absent = []
            fallbacks = 0
            for key in (key for key in KEYS if key.startswith(z)):
                steps = stages["predictions"][key]["row"]["traces"][h]
                for step, t in zip(steps, range(-55, 1, 5), strict=True):
                    require(
                        step["end_ns"] == t * SECOND
                        and step["evidence_intervals"] == [t * SECOND],
                        key,
                    )
                    require(
                        sum(step["regime_counts"]) == 2048
                        and 0 < step["ess"] <= 2048 + 1e-8,
                        key,
                    )
                    require(step["resampled"] == (t < 0 and step["ess"] < 1024), key)
                    probs = step["regime_probabilities"]
                    close(sum(probs), 1, key)
                    require(
                        min(probs) >= 0 and 1 <= step["unique_ancestors"] <= 2048, key
                    )
                    if probs["ABC".index(z) if t > -30 else 0] == 0:
                        absent.append([key, t])
                    ess.append(step["ess"])
                    fallbacks += step["fallbacks"]
                ancestors.append(steps[-1]["unique_ancestors"])
            diagnostics[f"{h}-{z}"] = dict(
                min_ess=min(ess),
                min_cut_ancestors=min(ancestors),
                median_cut_ancestors=float(np.median(ancestors)),
                zero_support=absent,
                fallbacks=fallbacks,
            )
    return diagnostics


def inspect(verify_replay):
    manifest, stages, receipt = load_archive()
    model = read(BASE / "models.json")
    require(
        digest(model) == manifest["snapshot"]["model"] and model["median"] == 15,
        "model lock",
    )
    summary = read(ARCHIVE / "summary.json")
    rows = reconstruct(manifest, stages, receipt, model, verify_replay)
    groups, occupied = check_populations(rows, summary, model)
    return dict(
        freeze=FREEZE,
        joined=digest(rows),
        matched_histories=len(rows),
        matched_outcome_replay=verify_replay,
        deadline_windows=8 * len(rows),
        forecast_cells=len(HALVES) * len(rows) * 4,
        forecast_pairs=len(HALVES) * len(rows) * 256,
        calibration_bins=8 * 4 * 4 * 2 * 10,
        occupied_bins=occupied,
        bootstrap_indices_sha256=check_bootstrap(groups, summary, manifest),
        unique_physical_keys=check_subkeys(manifest),
        filter_diagnostics=trajectory_checks(stages),
        absolute_tolerance=1e-12,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--replay",
        action="store_true",
        help="Reconstruct only the sealed evaluator pairs under the original tapes.",
    )
    args = parser.parse_args()
    print(json.dumps(inspect(args.replay), indent=2, sort_keys=True, allow_nan=False))
