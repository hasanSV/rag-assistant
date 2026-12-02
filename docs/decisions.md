# Decisions

Each entry: what was chosen, what the alternative was, and why.

## 001: uv for packaging and environments

- **Chosen:** uv
- **Alternatives:** pip + requirements.txt, Poetry
- **Why:** One tool for the virtual environment, dependencies and the lock file.
  The lock file pins exact versions, so CI and my laptop install the same thing.
