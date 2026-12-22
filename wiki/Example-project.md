# Example: use el_claviger in your project

This page follows one new project, `my-energy-study`, from start to finish. It needs two keys:

- **CODERS** (Canadian Open-source Database for Energy Research and Systems modelling), for power plants;
- **EDH** (Earth Data Hub), for ERA5 weather data.

You save each key once in el_claviger. After that, any project can use it. The two folders sit side by side:

```text
work/
├── Claviger/            your keys live here
└── my-energy-study/     your project
```

## 1. Get el_claviger

[Install](Install.md) `git`, `gpg` and `uv` first. Then:

```bash
cd ~/work
git clone https://github.com/eliasinul/Claviger.git
cd Claviger
git config core.hooksPath hooks      # refuse commits that contain a key
```

## 2. Find out where to get each key

```bash
./el_claviger.py guide coders
./el_claviger.py guide edh
```

Each guide shows what the service gives, where to get a key and how to use it.

## 3. Save the keys

Make two text files in `keys/`. Replace the example values with your own.

`keys/coders_api.yaml`:

```yaml
Default_user: YourName
api_keys:
  YourName: your_coders_key
```

`keys/edh_api.yaml`, the token alone:

```yaml
your_earth_data_hub_token
```

Make them private and check them:

```bash
chmod 600 keys/coders_api.yaml keys/edh_api.yaml
./el_claviger.py status
```

Both should say `ok`. For other services, see [Save your keys](Save-your-keys.md).

## 4. Make a backup

```bash
./el_claviger.py lock
```

This asks for a passphrase and makes `vault.gpg`. Copy that file to
[your own private storage](Back-up-and-restore.md#where-to-keep-vaultgpg), never to git.

## 5. Use the keys in your project

> **🔀 These are three alternatives. You do not need all three.** Choose the one that fits each program:
>
> | Alternative | Choose it when your program | Use |
> |---|---|---|
> | **1** | is your own Python code | `claviger_key` |
> | **2** | reads an environment variable | `run` |
> | **3** | reads a key file | `link` |

### Alternative 1: in your own Python code

Add the packages to your project, for example with `uv add pyyaml requests`. Then:

```python
import sys
sys.path.insert(0, "/home/you/work/Claviger")   # your Claviger folder
from el_claviger import claviger_key
import requests

response = requests.get(
    "https://api.sesit.ca/generators",
    params={"province": "BC", "key": claviger_key("coders")},   # do not print the key
)
response.raise_for_status()
print(len(response.json()), "generators")
```

### Alternative 2: in a program that reads an environment variable

Your script, `my-energy-study/weather.py`, reads the variable:

```python
import os

token = os.environ["EARTHDATAHUB_API_KEY"]   # do not print it
```

Start it through el_claviger, from the `Claviger` folder:

```bash
./el_claviger.py run edh -- python ../my-energy-study/weather.py
```

Only that program receives the key. `run` works for `edh`, `cds`, `gurobi` and `rclone`, not for
`coders`.

### Alternative 3: in a project that reads a key file

RESource and PyPSA_BC work this way: they look for the key in `credentials/`. The project must be a
git repo that ignores that folder, or `link` stops.

```bash
echo "credentials/" >> ../my-energy-study/.gitignore
./el_claviger.py link coders ../my-energy-study
```

The project now has `credentials/coders_api.yaml`, a link to the file in `keys/`. When you change the
key in `keys/`, every linked project gets the new one.

## 6. Check before you push

```bash
./el_claviger.py leaks ../my-energy-study
```

It should say `0 tracked file(s) contain a key`. It does not search git history.

## 7. Move to another computer

Clone el_claviger there, copy your `vault.gpg` into the folder, and run:

```bash
./el_claviger.py unlock
```

The backup holds the keys, not the links, so run `link` again for each project that needs it.

## In short

| You want to | Use |
|---|---|
| read a key in Python | `claviger_key("coders")` |
| give a key to one program | `./el_claviger.py run edh -- <command>` |
| give a key file to a project | `./el_claviger.py link coders <project>` |
| look for leaked keys | `./el_claviger.py leaks <project>` |
| back up and restore | `./el_claviger.py lock` and `./el_claviger.py unlock` |

Service not in the list? [Add your own](Add-a-service.md).

---

Back: [Use your keys](Use-your-keys.md) · [Wiki home](README.md) · Next: [Back up and restore](Back-up-and-restore.md)
