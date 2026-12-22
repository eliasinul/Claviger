# Save your keys

Already have key files in your projects? `./el_claviger.py collect` copies them for you. Otherwise,
make them by hand as below.

## File names and formats

Each key is a plain text file in `keys/`. The file name and the format must match this table,
because the script and the projects look for exactly these.

**Never push these files to git.** Git ignores `keys/`, and the
encrypted `vault.gpg` goes to your own private storage. See [What must never go to git](README.md#what-must-never-go-to-git).

| Service | File in `keys/` | File type | What goes in it |
|---|---|---|---|
| CODERS (Canadian Open-source Database for Energy Research and Systems modelling) | `coders_api.yaml` | YAML | user name and key, see below |
| Earth Data Hub (EDH), for ERA5 weather data | `edh_api.yaml` | YAML | the token alone on one line |
| Copernicus Climate Data Store (CDS), for ERA5 weather data | `cdsapirc` (no extension) | YAML | `url:` and `key:` lines |
| CORINE Land Cover (CLC), from the Copernicus Land Monitoring Service | `clc_api.json` | JSON | the file downloaded from the site, unchanged |
| Zotero | `zotero_api.yaml` | one text line | `username:key`, no space after the colon |
| Google Drive links | `gdrive.yaml` | YAML | file name and link, both in quotes |
| Gurobi | `gurobi.lic` | licence file | the file from Gurobi, unchanged |
| GitHub, rclone, SSH | `git-credentials`, `rclone.conf`, `id_rsa` | as made by each program | copied by `collect`; do not write by hand |

## Examples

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

## Save the file

1. Open the file in a text editor, not in Word. In the terminal: `nano keys/coders_api.yaml`.
   Paste the text, then press Ctrl+O and Enter to save, and Ctrl+X to close.
2. Make it private: `chmod 600 keys/coders_api.yaml`.
3. Check it: `./el_claviger.py status` should say `ok`. This checks that the file exists and is
   private, not that the provider accepts the key.
4. Update the encrypted backup, see [Back up and restore](Back-up-and-restore.md).

## Which copy to edit

In RESource, PyPSA_BC and VRE_studies_WB6 the files in `credentials/` are links to `keys/`.
Editing either one changes the same file. For CDS, Gurobi, GitHub, rclone and SSH the programs
read the original in the home folder, so change that one and then run
`./el_claviger.py collect --force`. That command replaces every vault copy that differs from its source.

Never put a real key in this wiki, in `registry.yaml` or in `GUIDE.md`: they go to GitHub.

## Replace a key

1. Create the new key at the provider. `./el_claviger.py guide <service>` shows the address if known.
2. Revoke the old key there.
3. Save the new one as above, then run `./el_claviger.py lock` again.

Linked projects pick up the change. Projects with their own copy do not.

---

Back: [Install](Install.md) · [Wiki home](README.md) · Next: [Use your keys](Use-your-keys.md)
