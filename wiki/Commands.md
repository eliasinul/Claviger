# Commands

Type these inside the `Claviger` folder.

```bash
./el_claviger.py list                        # every known service
./el_claviger.py status                      # which keys are present and private
./el_claviger.py guide coders                # data, use, projects, where to get a key
./el_claviger.py identify https://api.sesit.ca/tables    # which service is this?
./el_claviger.py scan ../PyPSA_BC            # services a project uses, and unknown APIs
./el_claviger.py collect                     # copy key files from sibling projects and home
./el_claviger.py link edh ../PyPSA_BC        # link a project's key file to the vault
./el_claviger.py run gurobi -- python solve.py           # run a program with the vault's licence
./el_claviger.py leaks ..                    # tracked files that contain one of these keys
./el_claviger.py lock                        # encrypt keys/ to vault.gpg
./el_claviger.py unlock                      # restore keys/ from vault.gpg
./el_claviger.py book                        # rewrite GUIDE.md from registry.yaml
```

The tool does not print key values, and it does not test whether a provider still accepts a key.

| Option | What it does |
|---|---|
| `collect --force` | replaces every vault copy that differs from its source |
| `unlock --force` | replaces every local key that differs from the backup |
| `link ... --replace` | links even if the project has its own file; the old one moves to `keys/replaced/` |
| `leaks ... --all` | also lists files that git does not track |

`leaks` checks the files as they are now. It does not search git history.

---

[Wiki home](README.md)
