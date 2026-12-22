# Back up and restore

## Back up

The keys are only on your computer until you do this:

```bash
./claviger.py lock
git add vault.gpg
git commit -m "Update vault"
git push
```

`lock` asks for a passphrase. Choose a long one and keep it in a password manager: without it the
backup cannot be opened, by anyone. If `git commit` asks who you are, run
`git config user.name "Your Name"` and `git config user.email "you@example.com"`, then repeat it.

`lock` replaces the whole backup with what is in `keys/` now. On a new computer, run `unlock` before
`lock`, or the keys you have not restored will be missing from the new backup.

## Restore

On another computer, follow [Install](Install.md) and run `./claviger.py unlock`.
The Gurobi licence is tied to one computer, so get a new one there.

If a key here differs from the backup, `unlock` keeps yours and says so. To take the backup's version,
run `./claviger.py unlock --force`.

---

Back: [Use your keys](Use-your-keys.md) · [Wiki home](README.md)
