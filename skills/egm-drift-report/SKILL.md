---
name: egm-drift-report
description: >-
  Compares design documents and EGM README contracts with the current source
  tree and writes a dated drift report. Use when the user invokes
  /egm-drift-report or when egm-bootstrap asks to check contract updates.
license: Apache-2.0
disable-model-invocation: true
---

# Detect drift in designs and code

Derived from the Elephant-Goldfish Model `egm-drift-report` skill. Run in this agent, one document at a time. Do not spawn subagents. Do not edit code or design documents.

## Inputs

- `path`: directory of design documents or contracts. Required when the user invokes this skill directly and does not pass a file list.
- `contracts`: optional list of contract files from `egm-bootstrap`. When present, review those files and skip the rest of the tree.

If neither is present, ask for a directory and wait.

## For each document

Read the document. Note the intent and every filename, symbol, route, enum, table, and invariant it states.

Locate the corresponding source. Use explicit paths when the document has them. Otherwise search for the named symbols. When a symbol has no link, say in the report that a path in the document would make the next run cheaper.

Read the current source. Compare the document with that text.

Report only differences:

- Missing feature: the document describes logic the source does not contain.
- Incomplete model: a struct, schema, or class is missing a field the document names.
- Logic shortcut: the source hardcodes a value where the document requires dynamic behavior.
- Architectural divergence: the source uses a different pattern, library, or protocol than the document.
- Undocumented source: source behavior in the scoped files is absent from the contract. Include this when the caller is `egm-bootstrap` or the user asks for coverage.

Classify each difference:

- `Missing implementation`: the document requires it and the source has no trace.
- `Intentional deviation`: the source differs and a commit, issue, comment, or later document records why. Cite that record. Do not propose a code change.
- `Unexplained deviation`: the source differs and nothing records why.

Priority is `High`, `Medium`, or `Low`, with one sentence. Rate higher when a reader who trusts the document would build the wrong thing.

Propose one action: `Code change`, `Design correction`, or `Accept deviation`.

Every difference cites the document path and line and the code file and line, or the searches that found nothing. Skip a difference you cannot cite. A document with no differences contributes the line `No drift detected.`

## Report

Append each document to `{YYYY-MM-DD}_DRIFT_REPORT.md` in the working directory, highest priority first. Use the date of the run.

```markdown
## <DOCUMENT_NAME>

* **[<classification>] <summary>**: <one sentence>
  * Design: <path:line>
  * Code: <file:line, or the searches that found nothing>
  * Record: <commit, issue, comment, or none>
  * Priority: <High|Medium|Low> — <reason>
  * Proposed action: <Code change|Design correction|Accept deviation>
```

When `egm-bootstrap` called this skill, also verify each documented method, route, enum, database table, and invariant against the local source, and record claims the source does not support.

Hand the report path back to the caller. A person decides which proposed action to take.
