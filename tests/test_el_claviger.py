"""Run: uv run pytest. Uses dummy keys only."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1]))
import el_claviger as c


@pytest.mark.parametrize("thing,name", [
    ("https://api.sesit.ca/tables?key=x", "coders"),
    ("https://data.earthdatahub.destine.eu/era5/x.zarr", "edh"),
    ("EARTHDATAHUB_API_KEY", "edh"),
    ("some/folder/my_saved_key.json", "clms"),
    ("globalwindatlas.info", "gwa"),
    ("https://notsesit.dev/", None),
])
def test_identify(thing, name):
    assert c.identify(thing) == name


@pytest.mark.parametrize("fmt,text,expected", [
    ("bare", "tok", ["tok"]),
    ("bare", "api_key: tok", ["tok"]),
    ("userkey", "me:tok", ["tok"]),
    ("keymap", "api_keys:\n  - a\n", ["a"]),
    ("keymap", "Default_user: B\napi_keys: {A: a, B: b}", ["b", "a"]),
    ("cdsrc", "url: https://x\nkey: k", ["k"]),
    ("licence", "TYPE=A\nKEY=k1\nCKEY=k2", ["k1", "k2"]),
    ("giturl", "https://me:tok@github.com", ["tok"]),
    ("rclone", "[r]\nuser = u\npass = p", ["p"]),
    ("people", "A: a\nB: b", ["a", "b"]),
    ("jsonkey", '{"private_key": "pem"}', ["pem"]),
])
def test_formats(tmp_path, fmt, text, expected):
    f = tmp_path / "k"
    f.write_text(text)
    assert c.secrets_in(f, fmt) == expected


def test_lock_round_trip(tmp_path, monkeypatch):
    keys = tmp_path / "keys"
    keys.mkdir()
    (keys / "a.yaml").write_text("dummy")
    phrase = tmp_path / "p"
    phrase.write_text("test")
    monkeypatch.setattr(c, "KEYS", keys)
    monkeypatch.setattr(c, "VAULT", tmp_path / "vault.gpg")
    c.main(["lock", "--passphrase-file", str(phrase)])
    assert b"dummy" not in c.VAULT.read_bytes()
    (keys / "a.yaml").unlink()
    c.main(["unlock", "--passphrase-file", str(phrase)])
    assert (keys / "a.yaml").read_text() == "dummy"
    assert (keys / "a.yaml").stat().st_mode & 0o777 == 0o600


def test_every_service_is_documented():
    for name, svc in c.registry().items():
        assert svc["title"] and svc["docs"] and svc["data"], name
        assert all(isinstance(row, str) for row in svc["data"]), f"{name}: quote numbers in data"
        if svc["access"] == "key":
            assert svc["use"], name


@pytest.mark.parametrize("name,expected", [
    ("coders", "your_coders_key"),
    ("edh", "your_earth_data_hub_token"),
    ("cds", "your_cds_key"),
    ("zotero", "your_zotero_key"),
    ("gdrive", "https://drive.usercontent.google.com/download?id=your_file_id"),
])
def test_wiki_examples_are_readable(tmp_path, name, expected):
    svc = c.registry()[name]
    page = (c.ROOT / "wiki/Save-your-keys.md").read_text()
    example = page.split(f"**`{svc['file']}`**", 1)[1].split("```", 2)[1].split("\n", 1)[1]
    f = tmp_path / svc["file"]
    f.write_text(example)
    assert c.secrets_in(f, svc["format"]) == [expected]


def test_wiki_registry_examples_work(tmp_path, monkeypatch):
    page = (c.ROOT / "wiki/Add-a-service.md").read_text()
    examples = [part.split("```", 1)[0] for part in page.split("```yaml\n")[1:]]
    services = c.yaml.safe_load("services:\n" + "".join(examples))["services"]
    monkeypatch.setattr(c, "registry", lambda: services)
    monkeypatch.setattr(c, "KEYS", tmp_path)
    (tmp_path / services["myapi"]["file"]).write_text("dummy_key\n")
    assert c.identify("https://data.example.org/file") == "mydata"
    assert c.identify("https://api.example.com/v1") == "myapi"
    assert c.claviger_key("myapi") == "dummy_key"
