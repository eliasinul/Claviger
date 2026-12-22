# Similar tools

el_claviger is not the first tool to store keys. These are well-known alternatives, as of December 2026.

| Tool | What it does | Compared with el_claviger |
|---|---|---|
| [pass](https://www.passwordstore.org/), [gopass](https://github.com/gopasspw/gopass) | password store on the command line, encrypted with GPG and kept in git | gopass can give each team member their own access; each secret stays encrypted on disk |
| [SOPS](https://github.com/getsops/sops) | encrypts secrets files so they can live in git | several people can open a file, each with their own key; `sops exec-env` is like `run` |
| [fnox](https://github.com/jdx/fnox) | loads secrets from encrypted files or many cloud and password services | the closest match: it also shares one global setup across projects |
| [Teller](https://github.com/tellerops/teller) | one command in front of secret stores you already have | does not store keys itself |
| [1Password CLI](https://developer.1password.com/docs/cli/), [Doppler](https://www.doppler.com/), [Infisical](https://infisical.com/) | secrets services with a `run` command | an account and a server; Infisical is open source and can run on your own server |
| [Gitleaks](https://github.com/gitleaks/gitleaks), [Betterleaks](https://github.com/betterleaks/betterleaks) | find leaked keys in git repos | find keys that are not in your vault, and search history; they do not store keys |

## What el_claviger adds

It is also a guide to data services. For each one it records what data the key opens, how to use it
and which projects need it, and `scan` finds the services a project uses.

It is very lightweight: one Python script and one package, with no server and no account beyond
GitHub. It is purpose-built to integrate with developers' everyday tools, and it handles the key files that energy modelling projects already read.

## When to use something else

- **A team with different access for each person:** SOPS, gopass or a secrets service. el_claviger has one
  passphrase that opens everything.
- **Keys must never be plain text on disk:** pass, gopass or a secrets service.
- **Checking old commits for leaks:** Betterleaks or Gitleaks. They work well next to el_claviger.

---

[Wiki home](README.md)
