# If something goes wrong

| Message | Meaning and fix |
|---|---|
| `uv: No such file or directory` | `uv` is not installed or the terminal is old. Open a new terminal, or repeat [Install](Install.md#2-install-the-tools). |
| `Permission denied` on `./el_claviger.py` | Run `chmod +x el_claviger.py`, or use `uv run --script el_claviger.py status`. |
| `No such file or directory: ./el_claviger.py` | You are in another folder. Run `cd ~/work/Claviger`. |
| `Authentication failed` from GitHub | Downloading needs no login, so check the address. To push to your own fork, use a [token](https://github.com/settings/tokens), not your GitHub password. |
| `readable by others` | Run `chmod 600` on the file that is shown. |
| `missing` | The file is not in `keys/`, or its name differs from the table in [Save your keys](Save-your-keys.md#file-names-and-formats). |
| a YAML error with `found character '\t'` | The file has a tab. Replace it with two spaces. |
| `gpg failed, usually a wrong passphrase` | Try again; check capital letters. |
| `Stopped: git does not ignore ...` | Add `credentials/*` to that project's `.gitignore`, then link again. |
| `Commit refused, these contain keys` | A key is in a file you are committing. Remove it from that file. |

---

[Wiki home](README.md)
