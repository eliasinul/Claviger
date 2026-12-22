# Use GitHub Codespaces

A Codespace is a ready computer in your browser. Everything is installed for you: Python 3.12,
`uv`, `gpg` and a virtual environment in `.venv` that is already active.

Use it to:

- [open a vault you already have](#open-your-vault), on any computer with a browser;
- [create your own `vault.gpg`](#create-your-own-vault) without installing anything.

In a Codespace you can type `claviger` instead of `./claviger.py` in every command in this wiki, and
Python code can use `from claviger import load` directly.

## Open your vault

1. On the repo page choose **Code > Codespaces > Create codespace on main**.
2. Wait until the terminal shows `Claviger is ready`. The first start takes a few minutes.
3. Restore your keys. Nothing appears while you type the passphrase; that is normal.

   ```bash
   claviger unlock
   claviger status
   ```

## Create your own vault

For someone who is starting with their own keys.

1. Make your own **private** copy of the repo on GitHub, for example a fork. You need access to this
   repo to do that.
2. In your copy choose **Code > Codespaces > Create codespace on main**, and wait for
   `Claviger is ready`. Skip the `claviger unlock` it suggests: the `vault.gpg` that came with the
   copy belongs to its previous owner, and only their passphrase opens it.
3. Add a key file. The names and formats are in [Save your keys](Save-your-keys.md).

   ```bash
   code keys/edh_api.yaml            # paste your key and save
   chmod 600 keys/edh_api.yaml
   claviger status                   # should say ok for edh
   ```

4. Encrypt your keys with a passphrase of your own, and push:

   ```bash
   claviger lock
   git add vault.gpg
   git commit -m "Create my vault"
   git push
   ```

`lock` replaces the previous owner's `vault.gpg` with yours. Keep the passphrase in a password
manager: nobody can open the vault without it. From then on, `unlock` restores your keys in any
Codespace or on your own computer.

## Before you finish

- After `unlock`, the readable keys are on that GitHub computer. **Delete the Codespace** when you
  finish, at <https://github.com/codespaces>. Closing the browser tab does not delete it.
- Changed a key there? Run `claviger lock` and push `vault.gpg` first, or the change is lost.
- `collect` finds nothing there, because your other projects are not in the Codespace.
- The Gurobi licence does not work there: it is tied to your own computer.
- Codespaces use your GitHub account's free hours, then cost money.

Next, [save](Save-your-keys.md) or [use](Use-your-keys.md) a key.

---

[Wiki home](README.md)
