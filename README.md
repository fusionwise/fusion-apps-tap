# FusionBrew Apps Tap

[Chinese](README_CN.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Validate Cask and Service manifests and generate a deterministic v1 apps index. No application binaries are included.

`make build` writes `dist/tap-index.json`. The initial catalog is empty by design: examples under `tests/` are not releases.

## Local checks

Requires Git, Make, Python 3.11+ with venv and pip.

```sh
make setup
make check
```

Use `make lint`, `make test` or `make build` for individual stages. `make clean` removes generated output.

## Delivery

Pull requests and pushes to `main` run the checks. Tags matching `v*` repeat them and archive the build as a workflow artifact, not a public release.

License: [Apache-2.0](LICENSE).

## Engineering policy

[Organization rules for contributors and agents](AGENTS.md) · [Review process](CONTRIBUTING.md)
