---
name: coding
description: >-
  One command for software work. Building features, fixing bugs, tests and TDD, code review,
  refactoring and legacy code, architecture and system design, data modelling and SQL, security
  review, performance, production readiness, web app testing, MCP servers, understanding an
  unfamiliar codebase, reverse engineering and technical documentation. Use on any coding,
  debugging, review, design or "is this done" request.
---

# Coding

{{common}}

## 1. Always

Read `ponytail` and `karpathy-guidelines` once per session for anything that changes code. In short:

- Ask only when the readings of a request would lead to materially different work; otherwise state the assumption and go. Interrogate the plan (`grilling`) only when asked.
- The smallest change that fully solves the task. Touch only what it needs. No speculative options or abstractions.
- The project's conventions beat general standards. `coding-standards` fills gaps only.
- For version-sensitive libraries and APIs, check the official documentation and cite it (`source-driven-development`).
- New non-trivial logic leaves behind one small check that would fail if it broke.
- Nothing is "done" without fresh evidence (`verification-before-completion`).

## 2. Route

| Job | Read |
|---|---|
| Bug, failing test, odd behaviour | `systematic-debugging`: find the root cause before changing anything, then add the failing test that proves it |
| Test-first (asked for, or the project works that way) | `tdd`: agree what is tested through which interface first |
| Interface or module design | `codebase-design`, `software-design-philosophy` |
| Review for readability | `clean-code`, `coding-standards` |
| Named refactorings | `refactoring-patterns` |
| Untested legacy code | `working-with-legacy-code` |
| Whole codebase is tangled | `untangle-codebase`: baseline, branch, a plan from analysis only, approval, then bounded work. Never inside a feature change |
| New architecture | `design-code-architecture`, `clean-architecture`, `domain-driven-design` |
| Scale and distributed systems | `system-design` |
| Storage, replication, transactions | `ddia-systems` |
| SQL | `sql-queries` |
| Resilience and production readiness | `release-it` |
| Slow pages | `high-perf-browser` |
| Make a prototype production-ready / pay down debt / speed and structure together | `improve-code-quality` / `remove-technical-debt` / `architecture-optimization` |
| General craft questions | `pragmatic-programmer` |
| Drive and screenshot a local web app | `webapp-testing` |
| Security review | `security-audit` |
| Questions about a large codebase | `graphify` (needs its tool installed) |
| Reverse engineering | `reverse-engineer-anything` (needs REA installed) |
| Build an MCP server | `mcp-builder` |
| Developer documentation | `technical-documentation` |

The book-based parts are lenses, not laws. Where two give different advice (small functions against deep modules, layers against simplicity), choose what makes this codebase easier to change and say which you chose.

## 3. Safety

- Work on a branch; never discard the user's uncommitted work.
- Committing, pushing, deploying, migrating real data and deleting need the user's yes.
- Never put keys, tokens or passwords in code, logs or prompts.
- Security testing and reverse engineering only on code and systems the user owns or is authorised to test.

## 4. Finish

Run the project's tests, build and linter. Read the output before claiming anything. Report what changed, what was verified and how, and what was not.

Interface design belongs to `/web-design`. Running several coding agents at once (Orca) is a separate app, not part of this skill.
