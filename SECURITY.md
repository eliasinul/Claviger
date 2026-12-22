# Security

## Report a problem

Contact [@eliasinul](https://github.com/eliasinul) privately. Do not open an issue that contains a
key, or that shows how to get one.

## If a key has leaked

1. Revoke it at the provider first. `./el_claviger.py guide <service>` shows the address if known.
2. Create a new key and follow [Replace a key](wiki/Save-your-keys.md#replace-a-key).

Deleting the file from git is not enough: the key stays in the history.

## What el_claviger protects, and what it does not

- Files in `keys/` are plain text. Only file permissions protect them on your computer.
- `vault.gpg` is encrypted with AES-256 through `gpg`. It is as strong as its passphrase, and
  everyone who has the passphrase can read every key in it.
- `vault.gpg` is not kept in this repo. Old copies, in cloud storage or in git history, still open
  with their old passphrase. If a passphrase leaks, replace the keys too.
- The pre-commit check and `leaks` find only the keys in your vault, and do not search git history.
