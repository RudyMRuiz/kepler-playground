# kepler-playground

[![CI](https://github.com/RudyMRuiz/kepler-playground/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/RudyMRuiz/kepler-playground/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A deliberately tiny project for practising GitHub CI/CD with Kepler.

```
python fortune.py Ada
# Ada will find a missing sock today.
```

## Install

Download the `.whl` file from the [latest release](https://github.com/RudyMRuiz/kepler-playground/releases/latest), then:

```
pip install kepler_fortune-<version>-py3-none-any.whl
fortune Ada
fortune --version
```

## Develop

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
ruff check .
pytest
```

CI (`.github/workflows/ci.yml`) runs the same lint and tests, then builds the package and smoke-tests the built wheel, on every push to `main` and every pull request.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). By taking part you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
Found a security problem? Please follow [SECURITY.md](SECURITY.md) instead of opening an issue.

## License

[MIT](LICENSE)
