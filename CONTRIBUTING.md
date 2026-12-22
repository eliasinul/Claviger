# Contributing

## Set up

```bash
uv sync
git config core.hooksPath hooks
```

## Before you commit

```bash
uv run pytest
uv run ruff check .
./el_claviger.py book       # only if you changed registry.yaml
```

GitHub runs the same checks on every push and pull request.

## Rules

- Never commit a real key. Tests and examples use made-up values.
- The tool must not print key values.
- To add a service, see [Add your own data sources](wiki/Add-a-service.md). Edit `registry.yaml`, not `GUIDE.md`.
- Keep the examples in [Save your keys](wiki/Save-your-keys.md) working: the tests read them.
- Edit wiki pages in `wiki/`, not in the Wiki tab, then run `python3 wiki/publish.py`.
- Add a line to [CHANGELOG.md](CHANGELOG.md) under `Unreleased`.
