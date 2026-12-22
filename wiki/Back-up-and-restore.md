# Back up and restore

`vault.gpg` is one encrypted file that holds all your keys. Keep it in private storage, plug it into
el_claviger on any computer, and you are good to go.

## Make the file

```bash
./el_claviger.py lock
```

`lock` asks for a passphrase and writes `vault.gpg` in the `Claviger` folder. Choose a long passphrase
and keep it in a password manager: without it the file cannot be opened, by anyone.

`lock` replaces the whole file with what is in `keys/` now. On a new computer, run `unlock` before
`lock`, or the keys you have not restored will be missing from the new file.

## Where to keep vault.gpg

Until you copy it somewhere else, your backup is only on this computer. Git ignores it here, so it
does not go to the el_claviger repo.

| Place | How |
|---|---|
| Your own private git repo | make a separate **private** repo for it; copy the file there, commit and push |
| Cloud storage, such as Google Drive, OneDrive or Dropbox | upload the file to a folder that is not shared |
| USB drive | copy the file, and keep the drive somewhere safe |

- Store **only** `vault.gpg`. Never upload the `keys/` folder: those files are not encrypted.
- Do not keep the passphrase in the same place as the file.
- Do not share the file. Anyone with the file and the passphrase can read every key.

## Plug it in on another computer

1. Follow [Install](Install.md).
2. Copy your `vault.gpg` into the `Claviger` folder, next to `el_claviger.py`:

   ```bash
   cp /path/to/your/vault.gpg .
   ```

3. Restore the keys and check them:

   ```bash
   ./el_claviger.py unlock
   ./el_claviger.py status
   ```

Good to go: [use your keys](Use-your-keys.md). The Gurobi licence is tied to one computer, so get a
new one there.

If a key on this computer differs from the one in the file, `unlock` keeps yours and says so. To take
the one in the file, run `./el_claviger.py unlock --force`.

## Keep it up to date

After you add or change a key, run `lock` again and replace the copy in your storage. Your computers
do not sync by themselves: on each of the others, copy the new file in and run `unlock --force`. Change
keys on one computer at a time, because the last file you save replaces the others.

---

Back: [Use your keys](Use-your-keys.md) · [Wiki home](README.md)
