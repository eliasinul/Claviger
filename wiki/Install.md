# Install

You do this once per computer. You do not need to know Python. To avoid installing anything, use
[GitHub Codespaces](Codespaces.md) instead.

## 1. Check your computer

| System | Works? | What to do |
|---|---|---|
| Linux | yes; tested on Ubuntu 20.04 | open the Terminal app |
| macOS | expected to work, not tested | open the Terminal app |
| Windows 10 or 11 | only inside WSL (Linux for Windows), not tested | see below |

On Windows, open PowerShell as administrator, run `wsl --install`, restart the computer and
open the **Ubuntu** app. Type every command below in that Ubuntu window, not in PowerShell.
Keep the project in the Ubuntu home folder, not under `/mnt/c`, where `chmod` may have no effect.

## 2. Install the tools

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

## 3. Download Claviger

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
| You have a `vault.gpg` | copy it into the `Claviger` folder, run `./claviger.py unlock` and type the passphrase |
| Your keys are in sibling projects or in the home folder | `./claviger.py collect` |
| You have no key files yet | go on to [Save your keys](Save-your-keys.md) |

`collect` looks in the folder that contains `Claviger`. If the projects are somewhere else, use
`CLAVIGER_WORK=/path/to/projects ./claviger.py collect`.

All `./claviger.py` commands in this wiki are typed inside the `Claviger` folder.

## 4. Optional: use `claviger` from any folder

Install it as a package. Run this inside the `Claviger` folder:

```bash
uv tool install --editable .
```

You can then type `claviger` instead of `./claviger.py`, in any folder. Keep the `Claviger` folder,
because your keys and vault stay in it, and keep `--editable`, because it does not work without it.

**Do not run `pip install claviger`.** That installs [a different tool](https://pypi.org/project/claviger/)
with the same name, for SSH keys. This Claviger is not on PyPI, the Python package site; install it only
from this repo. Both tools use the command name `claviger`, so do not install the two together.

If the command is not found, run `uv tool update-shell` and open a new terminal.

---

[Wiki home](README.md) · Next: [Save your keys](Save-your-keys.md)
