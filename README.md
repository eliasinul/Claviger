<p align="center"><img src="wiki/images/logo.svg" alt="Claviger logo: a key" width="120"></p>

<h1 align="center">Claviger</h1>

<p align="center"><em>Latin: key-bearer.</em> One place for my API keys and solver licences.</p>

<p align="center"><a href="https://github.com/eliasinul/Claviger/wiki"><strong>Read the wiki</strong></a> · <a href="GUIDE.md">Guide to every service</a></p>

Claviger keeps every key in one private folder, tells you what each one opens, hands it to the
projects that need it, and makes an encrypted backup.

It is very lightweight, one script and one small package, and purpose-built to integrate with the tools developers already use: git, the terminal, Python,
environment variables and Codespaces. API keys are handled centrally and are not tied to any
repo: every project, clone or fork can use the same vault.

## Quick start

You need `git`, `gpg` and [`uv`](https://docs.astral.sh/uv/) on Linux, macOS or WSL
([how to install them](https://github.com/eliasinul/Claviger/wiki/Install)).

```bash
git clone https://github.com/eliasinul/Claviger.git
cd Claviger
git config core.hooksPath hooks      # refuse commits that contain a key
./claviger.py unlock                 # restore the keys; asks for the passphrase
./claviger.py status                 # see which keys are here
```

Then use a key:

```bash
./claviger.py guide edh                          # what it gives and how to use it
./claviger.py link edh ../PyPSA_BC               # give it to a project
./claviger.py run edh -- python my_script.py     # or to one program
```

After changing a key, run `./claviger.py lock` and push `vault.gpg`.

**Nothing to install?** [Use GitHub Codespaces](https://github.com/eliasinul/Claviger/wiki/Codespaces) to open your vault in the browser, or to
[create your own `vault.gpg`](https://github.com/eliasinul/Claviger/wiki/Codespaces#create-your-own-vault) from your own keys.

Something wrong: [see the fixes](https://github.com/eliasinul/Claviger/wiki/Troubleshooting).

## More

[Why I created it](https://github.com/eliasinul/Claviger/wiki#why-i-created-this-tool) · [Similar tools](https://github.com/eliasinul/Claviger/wiki/Similar-tools) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) ·
[Changelog](CHANGELOG.md) · [MIT licence](LICENSE)
