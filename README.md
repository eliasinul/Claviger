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

## Add a service

1. Put the key file in `keys/` and run `chmod 600` on it.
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
