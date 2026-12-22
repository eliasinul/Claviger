# Claviger

*Latin: key-bearer.* One place for my API keys and solver licences, with a guide to what each
key opens, how to use it and what data I take from it.

**Already set up?** Go to [`GUIDE.md`](GUIDE.md) for the services, or to
[Everyday commands](#everyday-commands).

**In a hurry?** Use [GitHub Codespaces](#quick-start-in-github-codespaces): nothing to install.

**New here?** Follow the steps in order. You do not need to know Python.

1. [Check your computer](#step-1-check-your-computer)
2. [Install the tools](#step-2-install-the-tools)
3. [Download Claviger](#step-3-download-claviger)
4. [Save your first key](#step-4-save-your-first-key)
5. [Use a key](#step-5-use-a-key)
6. [Back up your keys](#step-6-back-up-your-keys)

## Quick start in GitHub Codespaces

A Codespace is a ready computer in your browser. Everything is installed for you: Python 3.12,
`uv`, `gpg` and a virtual environment in `.venv` that is already active.

1. On the repo page choose **Code > Codespaces > Create codespace on main**.
2. Wait until the terminal shows `Claviger is ready`. The first start takes a few minutes.
3. Restore your keys. Nothing appears while you type the passphrase; that is normal.

   ```bash
   claviger unlock
   claviger status
   ```

In a Codespace you can type `claviger` instead of `./claviger.py` in every command here, and
Python code can use `from claviger import load` directly.

- After `unlock`, the readable keys are on that GitHub computer. **Delete the Codespace** when you
  finish, at <https://github.com/codespaces>. Closing the browser tab does not delete it.
- Changed a key there? Run `claviger lock` and push `vault.gpg` first, or the change is lost.
- `collect` finds nothing there, because your other projects are not in the Codespace.
- The Gurobi licence does not work there: it is tied to your own computer.
- Codespaces use your GitHub account's free hours, then cost money.

You can now skip to [Step 4](#step-4-save-your-first-key).

## Words used here

| Word | Meaning |
|---|---|
| API key, token | a password that lets a program download data in your name |
| terminal | the window where you type commands |
| repository, repo | a project folder whose history is kept by `git` |
| vault | the `keys/` folder; `vault.gpg` is its encrypted copy |
| environment variable | a named value that a program receives when it starts |

## Step 1. Check your computer

| System | Works? | What to do |
|---|---|---|
| Linux | yes; tested on Ubuntu 20.04 | open the Terminal app |
| macOS | expected to work, not tested | open the Terminal app |
| Windows 10 or 11 | only inside WSL (Linux for Windows), not tested | see below |

On Windows, open PowerShell as administrator, run `wsl --install`, restart the computer and
open the **Ubuntu** app. Type every command below in that Ubuntu window, not in PowerShell.
Keep the project in the Ubuntu home folder, not under `/mnt/c`, where `chmod` may have no effect.

## Step 2. Install the tools

| Tool | Version | Needed for |
|---|---|---|
| `git` | 2.9 or newer | downloading the project and keeping its history |
| `uv` | any recent version; tested with 0.12.1 | getting Python and the package, and running the script |
| `gpg` | 2.2.7 or newer | the encrypted backup |
| Python | 3.10 or newer | **do not install it yourself**; `uv` downloads it if it is missing |
| PyYAML | 6 or newer | **do not install it yourself**; `uv` does it on the first run |

You do not need conda, pip or a virtual environment. `uv` keeps a private environment for this
script, so your other projects are not affected. If a conda environment is active, you can leave
it active.

**Ubuntu, Debian or WSL**

```bash
sudo apt update
sudo apt install -y git gnupg curl nano
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**macOS**, with [Homebrew](https://brew.sh) installed

```bash
brew install git gnupg uv
```

Close the terminal, open a new one, and check. Each line should print a version number:

```bash
git --version
gpg --version
uv --version
```

If you have no administrator rights, ask your IT support for `git` and `gpg`. The `uv` line
does not need them.

## Step 3. Download Claviger

The repo is private, so GitHub asks who you are. For the password it wants a **token**, not your
GitHub password. Create one at <https://github.com/settings/tokens> with access to this repo.

```bash
mkdir -p ~/work
cd ~/work
git clone https://github.com/eliasinul/Claviger.git
cd Claviger
git config core.hooksPath hooks
```

The last line turns on the check that refuses any commit containing a key. Run it once after
every download.

Now start the script for the first time. It needs the internet, and may download Python:

```bash
./claviger.py status
```

You should see a list of services. `missing` is normal on a new computer: the keys are not on
GitHub. What to do next depends on your case:

| Your case | Do this |
|---|---|
| You have a `vault.gpg` backup in the repo | `./claviger.py unlock`, then type the passphrase |
| Your keys are in sibling projects or in the home folder | `./claviger.py collect` |
| You have no key files yet | go on to Step 4 |

`collect` looks in the folder that contains `Claviger`. If the projects are somewhere else, use
`CLAVIGER_WORK=/path/to/projects ./claviger.py collect`.

All commands below are typed inside the `Claviger` folder.

## Step 4. Save your first key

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

### How to save it

1. Open the file in a text editor, not in Word. In the terminal: `nano keys/coders_api.yaml`.
   Paste the text, then press Ctrl+O and Enter to save, and Ctrl+X to close.
2. Make it private: `chmod 600 keys/coders_api.yaml`.
3. Check it: `./claviger.py status` should say `ok`. This checks that the file exists and is
   private, not that the provider accepts the key.
4. Update the encrypted backup, see [Step 6](#step-6-back-up-your-keys).

In RESource, PyPSA_BC and VRE_studies_WB6 the files in `credentials/` are links to `keys/`.
Editing either one changes the same file. For CDS, Gurobi, GitHub, rclone and SSH the programs
read the original in the home folder, so change that one and then run
`./claviger.py collect --force`. That command replaces every vault copy that differs from its source.

Never put a real key in this README, in `registry.yaml` or in `GUIDE.md`: they go to GitHub.

## Step 5. Use a key

First read what the service gives and how it is used:

```bash
./claviger.py guide edh
```

Then choose one of three ways.

**A. A project that reads `credentials/`** (RESource, PyPSA_BC). Link it once, then run the
project as usual:

```bash
./claviger.py link edh ../PyPSA_BC
```

If the project already has its own file, add `--replace`. The old file moves to `keys/replaced/`.

**B. Any program that takes the key from an environment variable.** This works for `edh`, `cds`,
`gurobi` and `rclone`:

```bash
./claviger.py run edh -- python my_script.py
```

**C. Your own Python code**

```python
import sys
sys.path.insert(0, "/path/to/Claviger")   # the folder you downloaded
from claviger import load

key = load("coders")                      # do not print it
```

Your own environment needs PyYAML for this: `uv add pyyaml`, `pip install pyyaml` or
`conda install pyyaml`, whichever that project uses.

## Step 6. Back up your keys

The keys are only on your computer until you do this:

```bash
./claviger.py lock
git add vault.gpg
git commit -m "Update vault"
git push
```

`lock` asks for a passphrase. Choose a long one and keep it in a password manager: without it the
backup cannot be opened, by anyone. If `git commit` asks who you are, run
`git config user.name "Your Name"` and `git config user.email "you@example.com"`, then repeat it.

On another computer, do Steps 1 to 3 and run `./claviger.py unlock`. The Gurobi licence is tied to
one computer, so get a new one there.

## Everyday commands

```bash
./claviger.py list                        # every known service
./claviger.py status                      # which keys are present and private
./claviger.py guide coders                # data, use, projects, where to get a key
./claviger.py identify https://api.sesit.ca/tables    # which service is this?
./claviger.py scan ../PyPSA_BC            # services a project uses, and unknown APIs
./claviger.py collect                     # copy key files from sibling projects and home
./claviger.py link edh ../PyPSA_BC        # link a project's key file to the vault
./claviger.py run gurobi -- python solve.py           # run a program with the vault's licence
./claviger.py leaks ..                    # tracked files that contain one of these keys
./claviger.py lock                        # encrypt keys/ to vault.gpg
./claviger.py unlock                      # restore keys/ from vault.gpg
./claviger.py book                        # rewrite GUIDE.md from registry.yaml
```

The tool does not print key values, and it does not test whether a provider still accepts a key.

## If something goes wrong

| Message | Meaning and fix |
|---|---|
| `uv: No such file or directory` | `uv` is not installed or the terminal is old. Open a new terminal, or repeat Step 2. |
| `Permission denied` on `./claviger.py` | Run `chmod +x claviger.py`, or use `uv run --script claviger.py status`. |
| `No such file or directory: ./claviger.py` | You are in another folder. Run `cd ~/work/Claviger`. |
| `Authentication failed` from GitHub | You typed the GitHub password. Use a token, see Step 3. |
| `readable by others` | Run `chmod 600` on the file that is shown. |
| `missing` | The file is not in `keys/`, or its name differs from the table in Step 4. |
| a YAML error with `found character '\t'` | The file has a tab. Replace it with two spaces. |
| `gpg failed, usually a wrong passphrase` | Try again; check capital letters. |
| `Stopped: git does not ignore ...` | Add `credentials/*` to that project's `.gitignore`, then link again. |
| `Commit refused, these contain keys` | A key is in a file you are committing. Remove it from that file. |

## Replace a key

1. Create the new key at the provider. `./claviger.py guide <service>` shows the address if known.
2. Revoke the old key there.
3. Save the new one as in Step 4, then run `./claviger.py lock` again.

Linked projects pick up the change. Projects with their own copy do not.

## What is in this folder

| Path | Content | On GitHub |
|---|---|---|
| [`GUIDE.md`](GUIDE.md) | every service, its key, how to use it, what data it gives | yes |
| `registry.yaml` | the source of the guide: hosts, file names, data, projects | yes |
| `claviger.py` | the script | yes |
| `keys/` | the real key files and solver licences | **no** |
| `vault.gpg` | encrypted copy of `keys/`, made by `lock` | yes, once made |
| `.devcontainer/` | the Codespaces setup | yes |
| `pyproject.toml`, `uv.lock` | the packages and their exact versions | yes |
| `hooks/` | the check that refuses commits containing a key | yes |
| `tests/` | tests with dummy keys: `uv run pytest` | yes |

## Add a service

1. Put the key file in `keys/` and run `chmod 600` on it. For a new service, the token alone
   on one line in `<service>_api.yaml` is the simplest format (`format: bare`).
2. Add an entry to `registry.yaml`; the fields are explained at the top of that file.
3. Run `./claviger.py status`, then `./claviger.py book` to update `GUIDE.md`.
