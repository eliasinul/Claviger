<p align="center"><img src="images/logo.svg" alt="Claviger logo: a key" width="120"></p>

<h1 align="center">Claviger wiki</h1>

<p align="center"><em>Latin: key-bearer.</em> One place for your API keys and solver licences.</p>

## Why I created this tool

I build energy system models, and each project needs data from several services. My API keys ended
up scattered: the key for CODERS (Canadian Open-source Database for Energy Research and Systems
modelling) alone sat in three projects, and others were in my home folder. Each new project or fork meant finding the right key, copying it again and remembering how to use it.

I wanted one place that holds my keys, tells me what each one is for, and works with any project
without changing it. So I made Claviger.

## The problem

Energy models take data from many services, and most of those services want a key. Over time:

- the same key is copied into many projects, and nobody knows which copy is current;
- you forget what a key opens, or where to get a new one;
- a key can end up on GitHub by accident;
- a new computer means hunting for every key again.

## What Claviger does

| Problem | Answer |
|---|---|
| Copies everywhere | One folder, `keys/`, holds them all. Projects link to it. |
| "What was this key for?" | `guide` shows what each service gives, how to use it and, if known, where to get a key. |
| Keys on GitHub | Git ignores `keys/`, and a check refuses commits to this repo that contain a key. `leaks` looks for keys in your other projects. |
| New computer | `lock` encrypts all keys into one file, `vault.gpg`. Keep it in private storage; `unlock` brings the keys back. |

## Lightweight, and made for your tools

Claviger is very lightweight: one Python script and one small package, PyYAML. There is no server, no
background program and no account beyond GitHub.

It is purpose-built to integrate with the tools developers already use: git, the terminal, Python,
environment variables and Codespaces. It handles API keys centrally, and it does not depend on a
specific repo or fork:

- **Any repo, clone or fork.** The keys live outside your projects. A new fork links to the same
  vault, so there is no key to copy and nothing to change when you switch.
- **Any program or language.** A program can get its key from a file, an environment variable or
  Python. Programs that read a file or a variable need no code changes.
- **One place to update.** Change a key once and every linked project gets it.

[Use your keys](Use-your-keys.md) shows each way.

## How it works

```mermaid
flowchart LR
    P[Your key files] -->|collect| K["keys/<br>on your computer"]
    K -->|link| A["Any repo, clone or fork"]
    K -->|run| B[Programs]
    K -->|load| C[Python code]
    K <-->|lock / unlock| V["vault.gpg<br>encrypted, in your private storage"]
```

The files in `keys/` are plain text, private to your user account. Only `vault.gpg` is encrypted.

## Services and their full names

These services need a key:

| Short name | Full name | What it gives |
|---|---|---|
| CODERS | Canadian Open-source Database for Energy Research and Systems modelling | power plants, substations and transmission lines in Canada |
| ERA5 | ECMWF Reanalysis, version 5. ECMWF is the European Centre for Medium-Range Weather Forecasts | hourly weather data for wind and solar |
| EDH | Earth Data Hub, part of Destination Earth | ERA5, with no request queue |
| CDS | Copernicus Climate Data Store | ERA5, through a request queue |
| CLC | CORINE Land Cover. CORINE is Coordination of Information on the Environment | land cover maps of Europe |
| CLMS | Copernicus Land Monitoring Service | the service that supplies CLC |
| EIA | United States Energy Information Administration | US energy statistics |

Zotero, Google Drive, Gurobi, GitHub, rclone and SSH (Secure Shell) keys can be kept here too. The
[guide to every service](../GUIDE.md) lists them all, with the open services that need no key.

## What must never go to git

**The keys for these services must never be pushed to git**, not even to a private repo. Anyone who
can read the repo, now or later, could use them in your name.

- Git ignores everything in `keys/` except its short note.
- The pre-commit check refuses a commit to this repo that contains a key from your vault. Turn it on
  once after each download: `git config core.hooksPath hooks`.
- `vault.gpg`, the encrypted copy, is not kept in this repo either. Keep it in
  [your own private storage](Back-up-and-restore.md#where-to-keep-vaultgpg).
- In your other projects, `credentials/` must be in `.gitignore`. `link` stops if the key file is not
  ignored.

Take care with the data too. CODERS tables are covered by an agreement with the data owners, so do
not push or share them. For other services, check the licence before you share what you download.

## Similar tools

Other good tools store or share secrets: [pass and gopass](https://github.com/gopasspw/gopass),
[SOPS](https://github.com/getsops/sops), [fnox](https://github.com/jdx/fnox),
[1Password CLI](https://developer.1password.com/docs/cli/), [Doppler](https://www.doppler.com/) and
[Infisical](https://infisical.com/). Many of them do more, especially for teams.

Claviger stays small, and adds a guide to what each key opens and which projects use it.
[Similar tools](Similar-tools.md) compares them and says when to choose another one.

## Start here

1. [Install](Install.md), or use [GitHub Codespaces](Codespaces.md) with nothing to install.
   You can also [create your own `vault.gpg`](Codespaces.md#create-your-own-vault) there
2. [Save your keys](Save-your-keys.md)
3. [Use your keys](Use-your-keys.md)
4. [Back up and restore](Back-up-and-restore.md)

## Look something up

- [Commands](Commands.md)
- [If something goes wrong](Troubleshooting.md)
- [Add a service](Add-a-service.md)
- [Guide to every service](../GUIDE.md): its key, how to use it and what data it gives

## Words used here

| Word | Meaning |
|---|---|
| API key, token | a password that lets a program download data in your name |
| terminal | the window where you type commands |
| repository, repo | a project folder whose history is kept by `git` |
| vault | the `keys/` folder; `vault.gpg` is its encrypted copy |
| environment variable | a named value that a program receives when it starts |
