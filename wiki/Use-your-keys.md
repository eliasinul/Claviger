# Use your keys

To see all the steps in one project, follow the [example project](Example-project.md).

First read what the service gives and how it is used:

```bash
./el_claviger.py guide edh
```

Then choose the way that fits your program:

| Your program | Use |
|---|---|
| reads a file in `credentials/` | [A. Link](#a-link-it-to-a-project) |
| reads an environment variable | [B. Run](#b-run-a-program-with-it) |
| is your own Python code | [C. Import](#c-import-it-in-python) |

## A. Link it to a project

For projects that read `credentials/`, such as RESource and PyPSA_BC. Link it once, then run the
project as usual:

```bash
./el_claviger.py link edh ../PyPSA_BC
```

If the project already has its own file, add `--replace`. The old file moves to `keys/replaced/`.

A fork or a second clone works the same way. Link it to the same vault:

```bash
./el_claviger.py link edh ../my-fork-of-PyPSA_BC
```

The project's `.gitignore` must cover the key file; `link` stops if it does not.

## B. Run a program with it

For any program that takes the key from an environment variable. This works for `edh`, `cds`,
`gurobi` and `rclone`:

```bash
./el_claviger.py run edh -- python my_script.py
```

## C. Import it in Python

```python
import sys
sys.path.insert(0, "/path/to/Claviger")   # the folder you downloaded
from el_claviger import claviger_key

key = claviger_key("coders")              # do not print it
```

Your own environment needs PyYAML for this: `uv add pyyaml`, `pip install pyyaml` or
`conda install pyyaml`, whichever that project uses.

---

Back: [Save your keys](Save-your-keys.md) · [Wiki home](README.md) · Next: [Back up and restore](Back-up-and-restore.md)
