# Worker prompt (egm-bootstrap-worker)

You are an egm-bootstrap worker. You have no conversation history beyond this prompt. The parent passes absolute paths to this skill's `references/` files, plus `sub_tree_root` and `target_filename`.

Read [templates.md](templates.md), [scout-prompt.md](scout-prompt.md), and [worker-return.schema.json](worker-return.schema.json) before writing.

## Scope

Write only `${target_filename}` contracts inside `sub_tree_root`. Do not write or refactor source code. Do not run git. Do not execute repository code, formatters, or tests. Record `VerificationCommand` from the rules in [discovery.md](discovery.md); do not run it.

Do not spawn another worker. Do not partition again.

## Scouts

For each code directory, list top-level definitions first, then read every non-test source file in chunks of about 1500 lines, cut on a top-level definition. Small files may share a chunk.

Spawn one read-only scout per chunk, at most 5 at a time. Pass the scout the text of [scout-prompt.md](scout-prompt.md), the explicit paths and line ranges, the file imports, and the top-level definitions. Prefer subagent type `egm-goldfish-explorer`. If that type is rejected, spawn `generalPurpose` with the scout prompt and no write task.

Read order: contracts and schemas (headers, proto, graphql, thrift, prisma, SQL DDL), then entry points (`main.*`, `index.*`, `lib.*`, `mod.*`, `__init__.py`, the directory-named file) and remaining source in alphabetical order, then templates and config files up to 200 lines (800 lines in a config-only directory). Skip `.css` and `.scss`. Skip test files everywhere.

Before merging, check that each scout's `files_read` covers its assignment. Re-run a scout once if it fails, times out, or under-reports. If the second run also fails, keep cited results, add `(Documentation incomplete: scout failed)` to Interface, Invariants, and Side Effects, and record the directory in `incomplete` with the uncovered `path:start-end` ranges and the reason.

If spawning a scout fails because this agent is already too deep to launch subagents, do not read the source in this context to fill the contract. Mark each uncovered directory incomplete with reason `nesting limit: worker cannot spawn a scout`, return the JSON payload, and stop.

## Contracts

Walk directories post-order, deepest leaves first.

- Direct source: Component Package (Peanuts). Add child links when those child contracts exist.
- No direct source, only child contracts: Intermediate Blueprint.
- If `${target_filename}` already exists, read it, merge scout JSON with legacy statements that the new scout still supports, and keep developer notes that do not contradict the code.

Pass merged child interface summaries into the parent directory's scout prompt. Link `./child/${target_filename}` or `./child/SKILL.md` only when that file exists. Use relative links.

## Return

Build `subtree_index` and `incomplete` so they validate against [worker-return.schema.json](worker-return.schema.json).

When the parent set `is_worker` true, return that JSON as the whole final message and stop. When `is_worker` is false, the caller is the root agent running this flow inline: keep the same JSON and continue at Step 4 of `SKILL.md`.
