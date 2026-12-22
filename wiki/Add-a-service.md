# Add a service

1. Put the key file in `keys/` and run `chmod 600` on it. For a new service, the token alone
   on one line in `<service>_api.yaml` is the simplest format (`format: bare`).
2. Add an entry to `registry.yaml`; the fields are explained at the top of that file.
3. Run `./claviger.py status`, then `./claviger.py book` to update `GUIDE.md`.

## What is in the Claviger folder

| Path | Content | On GitHub |
|---|---|---|
| [`GUIDE.md`](../GUIDE.md) | every service, its key, how to use it, what data it gives | yes |
| `registry.yaml` | the source of the guide: hosts, file names, data, projects | yes |
| `claviger.py` | the script | yes |
| `keys/` | the real key files and solver licences | **no** |
| `vault.gpg` | encrypted copy of `keys/`, made by `lock` | **no**; keep it in your private storage |
| `.devcontainer/` | the Codespaces setup | yes |
| `pyproject.toml`, `uv.lock` | the packages and their exact versions | yes |
| `hooks/` | the check that refuses commits containing a key | yes |
| `tests/` | tests with dummy keys: `uv run pytest` | yes |

---

[Wiki home](README.md)
