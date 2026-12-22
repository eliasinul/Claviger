# Claviger

*Latin: key-bearer.* One place for my API keys, with a guide to which service each key
opens and what data I take from it.

| Path | Content | In git |
|---|---|---|
| `keys/` | the real key files and solver licences, one per service | no |
| [`GUIDE.md`](GUIDE.md) | **start here:** every service, its key, how to use it, what data it gives | yes |
| `registry.yaml` | each service: hosts, file names, data used, projects | yes |
| `claviger.py` | the command-line tool and Python loader | yes |
| `vault.gpg` | encrypted copy of `keys/`, made by `lock` | yes, once made |

## Use

Needs `uv`, and `gpg` for `lock` and `unlock`.

```bash
./claviger.py status                      # which keys are present and private
./claviger.py guide coders                # data used, projects, where to get a key
./claviger.py identify https://api.sesit.ca/tables
./claviger.py scan ../PyPSA_BC            # services a project uses, and unknown APIs
./claviger.py collect                     # copy key files from the sibling projects and home
./claviger.py book                        # rewrite GUIDE.md from registry.yaml
./claviger.py link edh ../PyPSA_BC        # symlink the project's key file to the vault
./claviger.py run edh -- python job.py    # pass the key as an environment variable
./claviger.py run gurobi -- python solve.py  # use the vault's solver licence
./claviger.py leaks ..                    # tracked files that contain one of these keys
```

From Python, with this folder on the path: `from claviger import load; key = load("edh")`.

The tool does not print key values. It also does not test whether a key still works.

## Save a key

Each key is a plain text file in `keys/`. The file name and the format must match this table,
because the script and the projects look for exactly these.

| Service | File in `keys/` | File type | What goes in it |
|---|---|---|---|
| CODERS | `coders_api.yaml` | YAML | user name and key, see below |
| Earth Data Hub | `edh_api.yaml` | YAML | the token alone on one line |
| Copernicus CDS | `cdsapirc` (no extension) | YAML | `url:` and `key:` lines |
| Copernicus land cover (CLC) | `clc_api.json` | JSON | the file downloaded from the site, unchanged |
| Zotero | `zotero_api.yaml` | one text line | `username:key`, no space after the colon |
| Google Drive links | `gdrive.yaml` | YAML | file name and link, both in quotes |
| Gurobi | `gurobi.lic` | licence file | the file from Gurobi, unchanged |
| GitHub, rclone, SSH | `git-credentials`, `rclone.conf`, `id_rsa` | as made by each program | copied by `collect`; do not write by hand |

Replace the example values with your own.

**`coders_api.yaml`**: the name under `Default_user` must also appear under `api_keys`.
Indent with two spaces, not a tab.

```yaml
Default_user: YourName
api_keys:
  YourName: your_coders_key
```

**`edh_api.yaml`**

```yaml
your_earth_data_hub_token
```

**`cdsapirc`**

```yaml
url: https://cds.climate.copernicus.eu/api
key: your_cds_key
```

**`zotero_api.yaml`**

```text
your_username:your_zotero_key
```

**`gdrive.yaml`**

```yaml
"BC_2024.nc": "https://drive.usercontent.google.com/download?id=your_file_id"
```

### Steps

1. Open the file, for example `nano keys/coders_api.yaml`, paste the key and save.
2. Make it private: `chmod 600 keys/coders_api.yaml`.
3. Check it: `./claviger.py status` should say `ok`. This checks that the file exists and is
   private, not that the provider accepts the key.
4. Update the encrypted backup: `./claviger.py lock`.

In RESource, PyPSA_BC and VRE_studies_WB6 the files in `credentials/` are links to `keys/`.
Editing either one changes the same file. For CDS, Gurobi, GitHub, rclone and SSH the programs
read the original in the home folder, so change that one and then run
`./claviger.py collect --force`. That command replaces every vault copy that differs from its source.

Never put a real key in this README, in `registry.yaml` or in `GUIDE.md`: they go to GitHub.

## Add a service

1. Put the key file in `keys/` and run `chmod 600` on it. For a new service, the token alone
   on one line in `<service>_api.yaml` is the simplest format (`format: bare`).
2. Add an entry to `registry.yaml`; the fields are explained at the top of that file.
3. Run `./claviger.py status`, then `./claviger.py book` to update `GUIDE.md`.

## Back up or move to another computer

```bash
./claviger.py lock      # asks for a passphrase, writes vault.gpg
git add vault.gpg && git commit -m "Update vault"
```

On the other computer, clone and run `./claviger.py unlock`. Without the passphrase the
vault cannot be recovered. After each clone run `git config core.hooksPath hooks`, which
turns on the check that refuses commits containing a key.

## Replace a key

Create the new key at the provider, revoke the old one, edit the file in `keys/`, then run
`lock` again. Linked projects pick up the change; projects with their own copy do not.
