import pytest


def test_identical_checkpoint_survives_resume_and_tampering_stops_it(tmp_path):
    from independent_evaluation.records import publish, read

    path = tmp_path / "fixture.json"
    publish(path, {"cells": [1, 2, 3, 4]})
    original = path.stat()
    with pytest.raises(FileExistsError):
        publish(path, {"cells": []})
    assert read(path)["cells"] == [1, 2, 3, 4]
    assert path.stat().st_ino == original.st_ino
    path.chmod(0o600)
    path.write_bytes(path.read_bytes().replace(b"4]", b"5]"))
    with pytest.raises(ValueError):
        read(path)
