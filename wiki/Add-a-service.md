# Add your own data sources

el_claviger knows the services listed in one text file, `registry.yaml`. Add an entry there and el_claviger
can recognise your data source, explain it and, if it needs a key, hand that key to your programs. You
do not need to write any code.

## Extend the registry

1. Open `registry.yaml` in a text editor and go to the end of the file.
2. Paste one of the examples below and change the values. Keep the spaces at the start of each line:
   two before the short name, four before each field.
3. If it needs a key, save the key file, see [Save your keys](Save-your-keys.md#save-the-file).
4. [Check it](#check-it).

### Example 1: an open source, no key

```yaml
  mydata:
    title: My Open Data Portal
    access: open
    hosts: [data.example.org]
    docs: https://data.example.org/docs
    data:
      - 'hourly demand, 2015 to 2024'
    used_by:
      my-project: demand input
```

### Example 2: a source that needs a key

Save the key alone on one line in `keys/myapi_api.yaml`, then add:

```yaml
  myapi:
    title: My Weather API
    access: key
    file: myapi_api.yaml
    format: bare
    env: MYAPI_KEY
    deploy: credentials/myapi_api.yaml
    hosts: [api.example.com]
    filenames: [myapi_api.yaml]
    get_key: https://example.com/account
    docs: https://example.com/docs
    use:
      - './el_claviger.py run myapi -- python job.py'
    data:
      - 'hourly wind speed'
    notes:
      - 'Free for research; check the licence before sharing.'
```

### What the fields mean

| Field | Needed? | Meaning |
|---|---|---|
| the first line, such as `mydata:` | yes | the short name you type in commands; use each name once |
| `title` | yes | the full name |
| `access` | yes | `open` for no key, `key` if it needs one |
| `docs` | yes | web page of the service |
| `data` | yes | what you take from it |
| `use` | if `access: key` | how to use the key |
| `file`, `format` | to store a key | name of the file in `keys/`, and how it is written; `bare` means the key alone |
| `hosts` | for `identify` and `scan` | web addresses that belong to it, without `https://` |
| `filenames` | for `identify` and `scan` | names of key files that belong to it |
| `env` | for `run` | the environment variable your program reads |
| `deploy` | for `link` | where your project expects the key file |
| `get_key`, `used_by`, `notes` | no | where to get a key, your projects, and anything to remember |

The top of `registry.yaml` lists every field and format.

- Put text that has a comma, a colon or only a number in quotes: `'demand, 2024'`.
- **Never write a key in `registry.yaml`.** It goes to GitHub; the key belongs in `keys/`.

### Check it

```bash
./el_claviger.py guide mydata                             # shows your entry
./el_claviger.py identify https://data.example.org/file   # should answer: mydata
./el_claviger.py scan ../my-project                       # finds it in your project
./el_claviger.py status                                   # for a key: should say ok
./el_claviger.py book                                     # adds it to GUIDE.md
```

If you see an error, look first for a missing quote or wrong spaces at the start of a line.

### Keep it or share it

- **Useful to others?** Send it as a pull request with `registry.yaml` and `GUIDE.md`, see
  [Contributing](../CONTRIBUTING.md).
- **Only for you?** Keep it in your own private fork. An update of el_claviger can then change the same
  file, so git may ask you to merge the two versions.

## What is in the Claviger folder

| Path | Content | On GitHub |
|---|---|---|
| [`GUIDE.md`](../GUIDE.md) | every service, its key, how to use it, what data it gives | yes |
| `registry.yaml` | the source of the guide: hosts, file names, data, projects | yes |
| `el_claviger.py` | the script | yes |
| `keys/` | the real key files and solver licences | **no** |
| `vault.gpg` | encrypted copy of `keys/`, made by `lock` | **no**; keep it in your private storage |
| `.devcontainer/` | the Codespaces setup | yes |
| `pyproject.toml`, `uv.lock` | the packages and their exact versions | yes |
| `hooks/` | the check that refuses commits containing a key | yes |
| `tests/` | tests with dummy keys: `uv run pytest` | yes |

---

[Wiki home](README.md)
