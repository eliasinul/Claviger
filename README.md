<p align="center"><img src="wiki/images/logo.svg" alt="el_claviger logo: a key" width="120"></p>

<h1 align="center">el_claviger</h1>

<p align="center">Say it <strong>el KLAV-ih-jer</strong> (/ɛl ˈklævɪdʒər/)</p>

<p align="center"><em>Claviger is Latin for key-bearer.</em> One place for my API keys and solver licences.</p>

<p align="center"><a href="https://github.com/eliasinul/Claviger/wiki"><strong>Read the wiki</strong></a> · <a href="GUIDE.md">Guide to every service</a></p>

el_claviger keeps every key in one private folder, tells you what each one opens, hands it to the
projects that need it, and makes an encrypted backup.

It is very lightweight, one script and one small package, and purpose-built to integrate with the tools developers already use: git, the terminal, Python,
environment variables and Codespaces. API keys are handled centrally and are not tied to any
repo: every project, clone or fork can use the same vault.

It holds keys for services such as CODERS (Canadian Open-source Database for Energy Research and
Systems modelling), ERA5 weather data (ECMWF Reanalysis, version 5) and CLC (CORINE Land Cover).
[See all the data sources](https://github.com/eliasinul/Claviger/wiki#why-i-created-this-tool).
**These keys must never be pushed to git**; keep the encrypted `vault.gpg` in your own
private storage.
[See the full names and the rules](https://github.com/eliasinul/Claviger/wiki#services-and-their-full-names).

> [!TIP]
> **You can add your own services.** el_claviger comes with 34, and you can extend it with any data source
> or API you use. Add a few lines to `registry.yaml`; no code is needed.
> [See how to add your own](https://github.com/eliasinul/Claviger/wiki/Add-a-service).

## Quick start

You need `git`, `gpg` and [`uv`](https://docs.astral.sh/uv/) on Linux, macOS or WSL
([how to install them](https://github.com/eliasinul/Claviger/wiki/Install)).

```bash
git clone https://github.com/eliasinul/Claviger.git
cd Claviger
git config core.hooksPath hooks         # refuse commits that contain a key
cp /path/to/your/vault.gpg .            # plug in your vault
./el_claviger.py unlock                 # restore the keys; asks for the passphrase
./el_claviger.py status                 # see which keys are here
```

No vault yet? [Save your first key](https://github.com/eliasinul/Claviger/wiki/Save-your-keys), then run `./el_claviger.py lock` to make one.

Then use a key:

```bash
./el_claviger.py guide edh                          # what it gives and how to use it
./el_claviger.py link edh ../PyPSA_BC               # give it to a project
./el_claviger.py run edh -- python my_script.py     # or to one program
```

After changing a key, run `./el_claviger.py lock` and copy the new `vault.gpg` to your private
storage. [How to keep and move your vault](https://github.com/eliasinul/Claviger/wiki/Back-up-and-restore).

**Nothing to install?** [Use GitHub Codespaces](https://github.com/eliasinul/Claviger/wiki/Codespaces) to open your vault in the browser, or to
[create your own `vault.gpg`](https://github.com/eliasinul/Claviger/wiki/Codespaces#create-your-own-vault) from your own keys.

Something wrong: [see the fixes](https://github.com/eliasinul/Claviger/wiki/Troubleshooting).

## More

[Why I created it](https://github.com/eliasinul/Claviger/wiki#why-i-created-this-tool) · [Similar tools](https://github.com/eliasinul/Claviger/wiki/Similar-tools) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) ·
[Changelog](CHANGELOG.md) · [MIT licence](LICENSE)

## Acknowledgements

[Claude Code](https://claude.com/claude-code), Anthropic's coding assistant, helped with the scripting,
the tests and bringing the repo to a standard layout.

---

**About el_claviger.** A purpose-built tool for a small community of energy modellers and developers who
work with the same set of tools. The aim is to make the modelling experience seamless. The developers
are open to adding more features, and they declare no competing interests.
[Suggest a feature](https://github.com/eliasinul/Claviger/issues)
