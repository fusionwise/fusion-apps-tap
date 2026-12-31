import hashlib
import pytest

from scripts.build_index import build


def record(root):
    path = root / "cask/sample.toml"
    path.parent.mkdir()
    path.write_text(
        'schema_version=1\nname="sample"\nversion="1.0.0"\nsha256="'
        + "0" * 64
        + '"\n'
        + 'bundle="org.example.sample"\n'
    )
    return path


def test_manifest_digest_not_archive_digest(tmp_path):
    path = record(tmp_path)
    index = build(tmp_path, "test")
    assert index["entries"] == [
        {"rel_path": "cask/sample.toml", "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    ]
    assert index["revision"] == "test"


def test_invalid_digest(tmp_path):
    path = record(tmp_path)
    path.write_text(path.read_text().replace("0" * 64, "g" * 64))
    with pytest.raises(ValueError):
        build(tmp_path, "test")


def test_duplicate(tmp_path):
    path = record(tmp_path)
    path.with_name("another.toml").write_bytes(path.read_bytes())
    with pytest.raises(ValueError):
        build(tmp_path, "test")


def test_service_needs_provider(tmp_path):
    (tmp_path / "service").mkdir()
    (tmp_path / "service/demo.toml").write_text(
        'schema_version=1\nname="demo"\nbundle="org.example.sample"\n'
    )
    with pytest.raises(ValueError):
        build(tmp_path, "test")
    record(tmp_path)
    assert len(build(tmp_path, "test")["entries"]) == 2


def test_service_cannot_shadow_cask(tmp_path):
    record(tmp_path)
    (tmp_path / "service").mkdir()
    (tmp_path / "service/sample.toml").write_text(
        'schema_version=1\nname="sample"\nbundle="org.example.sample"\n'
    )
    with pytest.raises(ValueError, match="duplicate"):
        build(tmp_path, "test")
