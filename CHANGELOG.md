# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- The vault: `collect`, `status`, `link`, `run`, `lock`, `unlock` and `claviger_key()` for Python.
- The service registry and its guide: `list`, `guide`, `identify`, `scan` and `book`.
- Six more open data services: GADM, Global Solar Atlas, WDPA, ESA WorldCover, HYDAT and Statistics Canada.
- Leak checks: `leaks`, and a pre-commit check that refuses commits containing a key.
- A Codespaces setup, a wiki and a logo.
- `vault.gpg` is no longer kept in the repo; each user keeps their own copy in private storage.
- An example project page in the wiki.
- MIT licence, contributing and security notes, and automatic tests on GitHub.

### Changed
- The tool is now called `el_claviger`; it was `claviger`. The script is `el_claviger.py`, Python code uses
  `from el_claviger import claviger_key` instead of `load`, and
  `CLAVIGER_WORK` is now `EL_CLAVIGER_WORK`.
