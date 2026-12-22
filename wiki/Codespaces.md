# Use GitHub Codespaces

A Codespace is a ready computer in your browser. Everything is installed for you: Python 3.12,
`uv`, `gpg` and a virtual environment in `.venv` that is already active.

Use it to:

- [open a vault you already have](#open-your-vault), on any computer with a browser;
- [create your own `vault.gpg`](#create-your-own-vault) without installing anything.

In a Codespace you can type `el_claviger` instead of `./el_claviger.py` in every command in this wiki, and
Python code can use `from el_claviger import claviger_key` directly.

## Open your vault

1. On the repo page choose **Code > Codespaces > Create codespace on main**.
2. Wait until the terminal shows `el_claviger is ready`. The first start takes a few minutes.
3. Drag your `vault.gpg` from your computer into the file list on the left, at the top level next to
   `el_claviger.py`.
4. Restore your keys. Nothing appears while you type the passphrase; that is normal.

   ```bash
   el_claviger unlock
   el_claviger status
   ```

## Create your own vault

For someone who is starting with their own keys.

1. On the repo page choose **Code > Codespaces > Create codespace on main**, and wait for
   `el_claviger is ready`.
2. Add a key file. The names and formats are in [Save your keys](Save-your-keys.md).

   ```bash
   code keys/edh_api.yaml            # paste your key and save
   chmod 600 keys/edh_api.yaml
   el_claviger status                   # should say ok for edh
   ```

3. Encrypt your keys with a passphrase of your own:

   ```bash
   el_claviger lock
   ```

4. In the file list, right-click `vault.gpg` and choose **Download**. Save it in
   [your private storage](Back-up-and-restore.md#where-to-keep-vaultgpg).

Keep the passphrase in a password manager: nobody can open the vault without it. From then on, plug
the file into any Codespace or computer and run `unlock`.

## Before you finish

- After `unlock`, the readable keys are on that GitHub computer. **Delete the Codespace** when you
  finish, at <https://github.com/codespaces>. Closing the browser tab does not delete it.
- Changed a key there? Run `el_claviger lock` and download `vault.gpg` first, or the change is lost.
- `collect` finds nothing there, because your other projects are not in the Codespace.
- The Gurobi licence does not work there: it is tied to your own computer.
- Codespaces use your GitHub account's free hours, then cost money.

Next, [save](Save-your-keys.md) or [use](Use-your-keys.md) a key.

---

[Wiki home](README.md)
