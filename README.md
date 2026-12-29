# skills-for-AI

17 skills for coding and saving tokens, shared by Claude Code, Codex and Antigravity. Selected from [revision-document](https://github.com/161seconds/revision-document).

Each session preloads only the skill names and descriptions, about 1,100 tokens (estimated at 4 characters per token). A `SKILL.md` body is read only when needed, so every skill you add costs a little in every session.

## Install

Requires Node.js. No need to clone the repo:

```bash
# Global, all three tools
npx skills add 161seconds/skills-for-AI -g --skill '*' -a claude-code codex antigravity --copy

# A few skills, one tool
npx skills add 161seconds/skills-for-AI -g --skill caveman tdd-workflow -a codex --copy
```

Drop `-g` to install into the current project. Run the command again when the repo is updated, because `--copy` installs a copy.

Codex and Antigravity share `~/.agents/skills`. Put Antigravity-only skills in `~/.gemini/config/skills`.

On Claude Code, do not install:

- `code-review`, `security-review`: they have the same names as built-in commands.
- `ponytail`, `frontend-design`, `systematic-debugging`, `verification-before-completion`: if you already have the ponytail, frontend-design and superpowers plugins.

On Codex, skip `ponytail` if the ponytail plugin is enabled.

The always-on rules are in [AGENTS.md](AGENTS.md) (in Vietnamese). Copy them into `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` or `~/.gemini/GEMINI.md`.

## Saving tokens

| Skill / tool | What it reduces |
| --- | --- |
| [caveman](skills/caveman/SKILL.md) | Wordy replies. Run `/caveman lite\|full\|ultra`. |
| [ponytail](skills/ponytail/SKILL.md) | Unneeded code and over-engineering. |
| [handoff](skills/handoff/SKILL.md) | Long session history: summarize it, then continue in a new session or another tool. Must be called by hand. |
| [RTK](https://github.com/rtk-ai/rtk) (CLI) | Shell command output. `winget install rtk-ai.rtk`, then `rtk init -g`, `rtk init -g --codex`, `rtk init --agent antigravity`. Measure with `rtk gain`. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) (CLI) | Context, logs, history. `uv tool install --python 3.13 "headroom-ai[all]"`, then `headroom wrap claude` or `headroom wrap codex`. Check with `headroom doctor`. |

## Coding

| Skill | When to use |
| --- | --- |
| [project-kickoff](skills/project-kickoff/SKILL.md) | Start a project or get to know an unfamiliar repo |
| [tdd-workflow](skills/tdd-workflow/SKILL.md) | Write features, fix bugs and refactor test-first |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | Find the root cause of a bug or failing test |
| [code-review](skills/code-review/SKILL.md) | Review a diff or PR |
| [security-review](skills/security-review/SKILL.md) | Work on auth, input, secrets, APIs or payments |
| [verification-before-completion](skills/verification-before-completion/SKILL.md) | Verify before reporting work as done |
| [frontend-design](skills/frontend-design/SKILL.md) | Build web interfaces |
| [dotnet-backend-patterns](skills/dotnet-backend-patterns/SKILL.md) | C#/.NET backends, EF Core, Dapper |
| [openapi-spec-generation](skills/openapi-spec-generation/SKILL.md) | Write or generate OpenAPI 3.1 specs |
| [api-contract-guard](skills/api-contract-guard/SKILL.md) | Check whether an API change breaks clients |
| [postgresql-table-design](skills/postgresql-table-design/SKILL.md) | Design PostgreSQL schemas |
| [sql-optimization-patterns](skills/sql-optimization-patterns/SKILL.md) | Slow queries, indexes, EXPLAIN |
| [migration-safety-review](skills/migration-safety-review/SKILL.md) | Review a migration before running it |
| [github-actions-templates](skills/github-actions-templates/SKILL.md) | CI/CD with GitHub Actions |

## Sources

This repo is licensed under [MIT](LICENSE). Skills from other sources keep their own license in their folder.

| Source | License | Skills |
| --- | --- | --- |
| [161seconds/api-contract-guard](https://github.com/161seconds/api-contract-guard), revision-document | MIT | `api-contract-guard`, `migration-safety-review`, `project-kickoff` |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | MIT (skill files) | `caveman` |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) 5.4.0 | MIT | `ponytail` |
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | `handoff` |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT | `tdd-workflow`, `code-review`, `security-review` |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | `systematic-debugging`, `verification-before-completion` |
| [wshobson/agents](https://github.com/wshobson/agents) | MIT | `dotnet-backend-patterns`, `postgresql-table-design`, `sql-optimization-patterns`, `github-actions-templates`, `openapi-spec-generation` |
| [anthropics/skills](https://github.com/anthropics/skills) | Apache 2.0 | `frontend-design` |
