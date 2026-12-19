"""Canonical, create-only evidence. Publish by hard link after flushing a sibling."""

import json
import os
from hashlib import sha256
from tempfile import NamedTemporaryFile


def encode(value):
    return json.dumps(
        value, allow_nan=False, sort_keys=True, separators=(",", ":")
    ).encode()


def digest(value):
    return sha256(encode(value)).hexdigest()


def publish(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = encode(dict(sha256=digest(payload), payload=payload)) + b"\n"
    with NamedTemporaryFile(dir=path.parent, prefix=".pending-") as tmp:
        tmp.write(data)
        tmp.flush()
        os.fchmod(tmp.fileno(), 0o444)
        os.fsync(tmp.fileno())
        os.link(tmp.name, path)


def read(path):
    record = json.loads(path.read_bytes())
    if record["sha256"] != digest(record["payload"]):
        raise ValueError(f"Invalid checkpoint digest for {path.name}")
    return record["payload"]
