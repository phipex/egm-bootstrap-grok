---
name: egm-bootstrap
description: >-
  Writes Elephant-Goldfish Model directory contracts for a source tree:
  Peanuts (leaf Interface, Invariants, Side Effects) and Hay (root blueprint).
  Use when the user invokes /egm-bootstrap or asks to bootstrap README
  contracts, Peanuts, or Hay for a path.
license: Apache-2.0
disable-model-invocation: true
---

# EGM Peanuts and Hay Bootstrap

Derived from the Elephant-Goldfish Model `egm-bootstrap` skill. This file is the Grok Build procedure. Read each linked reference before the step that names it. References are one directory below this file.

## When to run

Run only as the top-level agent, invoked as `/egm-bootstrap`. If this prompt says you were spawned as a subagent and `is_worker` is not true, stop and tell the user to invoke `/egm-bootstrap` on the main agent.

Grok Build lets the main agent and its direct children spawn subagents. A grandchild cannot spawn. Workers are direct children and may spawn scouts. Scouts must not spawn anyone.

## Inputs

- `path` (required): directory to bootstrap.
- `target_filename` (optional): contract filename. Default `README.md`.
- `is_worker` (internal): true when this agent is a worker. Default false.
- `sub_tree_root` (internal): partition root for a worker.

## Constraints

Write only `${target_filename}` contracts. Do not change source code. Do not commit. Do not execute repository code, formatters, scripts, or tests. Record verification commands; do not run them. Workers share the checkout and must not use a worktree or a cloud environment. Keep scratch files out of the workspace; skip them if you cannot create a private temp directory.

## Workflow

### Step 0

If `is_worker` is true, read [references/worker-prompt.md](references/worker-prompt.md) and follow it for `sub_tree_root`, then stop after the JSON return. Otherwise continue.

### Step 1

Read [references/discovery.md](references/discovery.md). Discover `path` breadth-first. Apply the 15-directory single-select gate before spawning anyone. Prune non-source and test-only directories. Record `VerificationCommand`.

### Step 2

- Pruned directory count is 5 or fewer: read [references/worker-prompt.md](references/worker-prompt.md) and run that flow inline on `path` with `is_worker` false. You may spawn read-only scouts. Do not spawn workers. Then go to Step 4.
- Pruned count is greater than 5: partition with the adaptive-depth rules in [references/discovery.md](references/discovery.md). Spawn at most 5 `generalPurpose` workers in parallel. Give each worker `is_worker=true`, its `sub_tree_root`, `target_filename`, and the absolute paths of [references/worker-prompt.md](references/worker-prompt.md), [references/scout-prompt.md](references/scout-prompt.md), [references/templates.md](references/templates.md), [references/discovery.md](references/discovery.md), and [references/worker-return.schema.json](references/worker-return.schema.json). Prefer subagent type `egm-bootstrap-worker` when it is listed; otherwise `generalPurpose` with the worker prompt inlined.

Wait for every worker. Each result must match [references/worker-return.schema.json](references/worker-return.schema.json). On timeout or failure, record that partition as incomplete and continue.

### Step 3

Scouts follow [references/scout-prompt.md](references/scout-prompt.md). Prefer `egm-goldfish-explorer`. A worker that cannot spawn a scout stops that subtree, as the worker prompt says. The root agent does not fill those contracts by reading the code itself.

### Step 4

Read [references/templates.md](references/templates.md).

1. Merge worker `subtree_index` and `incomplete` lists.
2. Write Intermediate Blueprint contracts for directories between `path` and the partition roots, bottom-up, with relative links to real files.
3. Write the root contract as Repository Root (Blueprint / Hay). If a contract already exists, keep its title and overview when they still match the tree, and replace claims the scouts do not support. If `path` itself has source files, scout them and add `## Local Interface & Invariants`.
4. Re-read every contract you created or edited. Interface, Invariants, and Side Effects cite `[file:symbol]` or `None`. Relative links point at files that exist. Bazel targets use `/...` or `:all`.

### Step 5

Ask one single-select question: "Do you want to run the EGM Drift Report on the generated contract updates to check for consistency with the codebase?"

Options: "Yes, run drift report on modified contracts"; "No, skip drift review".

If the answer is yes, read [../egm-drift-report/SKILL.md](../egm-drift-report/SKILL.md) and run it on the contracts this run created or edited. Check both source that those contracts do not mention and contract claims (methods, routes, enums, tables, invariants) that the local source does not support. Then return to this step's incomplete report.

If the answer is no, skip the drift skill.

For each incomplete directory, print the path relative to `path`, the uncovered `path:start-end` ranges, the reason, and the rerun line `egm-bootstrap path=<directory>` (plus `target_filename` when it is not `README.md`). Then stop.
