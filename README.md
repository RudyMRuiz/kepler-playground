# kepler-playground

A deliberately tiny project for practising GitHub CI/CD with Kepler.

```
python fortune.py Ada
# Ada will find a missing sock today.
```

## Develop

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
ruff check .
pytest
```

CI (`.github/workflows/ci.yml`) runs the same lint and tests on every push to `main` and every pull request.
