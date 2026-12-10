# Contributing to kepler-playground

Thanks for helping! This guide explains how a change gets from your idea into `main`.

> **Who can contribute right now:** this repository is a learning sandbox, so issues,
> pull requests and comments are limited to **invited collaborators**. The code is
> public, so feel free to read, fork and learn from it. Security problems can still
> be reported privately (see [SECURITY.md](SECURITY.md)).
>
> Pull requests that aren't linked to an issue **assigned to their author** are closed.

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

## Finding and claiming work

All planned work lives on the **[project board](https://github.com/users/RudyMRuiz/projects)**
(also linked from the repository's **Projects** tab).

| Column | Meaning |
|---|---|
| **Triage** | New issues a maintainer hasn't reviewed yet |
| **Backlog** | Accepted, but not ready to start |
| **Ready** | Clear acceptance criteria and sized: **pick from here** |
| **In progress** | Someone is assigned and working on it |
| **In review** | A pull request is open |
| **Done** | Merged and closed |

To claim an item:

1. Pick an issue in **Ready**. New here? Filter by `good first issue`.
2. Comment *"I'd like to work on this"*. A maintainer assigns it to you.
   Please wait for the assignment, so two people don't build the same thing.
3. Open your PR with **`Fixes #<issue number>`** in the description. The issue closes
   and the card moves to **Done** automatically when the PR merges.
4. If you can't finish, say so in the issue so it can go back to **Ready**.

### How issues are organised

- **Issue type** (set by the forms): **Feature** (written as a user story), **Bug**, or **Task**.
- **Epics** are Features with the `epic` label. Their pieces are linked as **sub-issues**.
- **Labels:** `area: …` says which part of the project; `needs-triage` / `needs-info` are
  the inbox; `good first issue` and `help wanted` invite contributors; `agent-ready`
  means a maintainer confirmed an AI agent may work on it.
- **Project fields:** Status (the columns), Priority (P0 urgent to P3 someday),
  Size (XS to XL; anything larger than L gets split).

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
