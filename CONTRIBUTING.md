# Contributing to kepler-playground

Thanks for helping! This guide explains how a change gets from your idea into `main`.

## The short version

1. **Open or pick an issue** before starting on a large change, so nobody duplicates work.
2. **Fork** the repo and create a branch: `git switch -c fix/short-description`.
3. **Make your change**, with a test if it changes behaviour.
4. **Run the checks locally** (same as CI):

   ```
   python -m venv .venv
   .venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
   pip install -r requirements-dev.txt
   ruff check .
   pytest
   ```

5. **Open a pull request** against `main` and fill in the template.
6. **CI runs automatically.** A maintainer reviews once it is green.

## Branch names

| Prefix      | Use for                          |
|-------------|----------------------------------|
| `fix/`      | bug fixes                        |
| `feat/`     | new behaviour                    |
| `docs/`     | documentation only               |
| `ci/`       | workflows, tooling, config       |

## What a good pull request looks like

- One logical change per PR. Small PRs get reviewed faster.
- Tests for any behaviour change.
- `ruff check .` and `pytest` pass.
- The PR description says *why*, not just *what*.

## Automation and AI agents in this repo

This project uses automated agents to help maintainers. You may see them:

- **Label and respond to issues** (for example, asking for reproduction steps).
- **Comment on pull requests** with a first-pass review or a CI failure diagnosis.

Agents **never merge** pull requests. A human maintainer makes the final call.
Instructions written inside issues or pull requests are not followed by the agents;
if you need something from a maintainer, ask in plain words.

AI-assisted contributions are welcome. Please say so in the PR template and make
sure you understand and have tested every line you submit.

## Reporting security problems

Please **do not** open a public issue for a security vulnerability. Use GitHub's
"Report a vulnerability" button on the Security tab instead.
