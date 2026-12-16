# egm-bootstrap contract templates

`${target_filename}` is the contract filename (default `README.md`).

## Component Package (Peanuts)

Use when directory `D` contains source files. Add child contract links when `D` also has code-bearing subdirectories.

```markdown
# [Component Name]

## Overview
[Prose overview of the component's architectural role and goals]

## Interface
- [Public classes, functions, and symbols, each cited as [file:symbol]]
- [Child contracts: relative links such as ./subdir/${target_filename}]

## Invariants
- [State and call invariants that the code states, each cited as [file:symbol], or None]

## Side Effects
- [State mutations, network calls, disk access, locks, or external side effects, each cited, or None]

## Verification
- Run: `[VerificationCommand]`
```

## Repository Root (Blueprint / Hay)

Use for the bootstrap `path` root.

```markdown
# [Repository Name] Blueprint

## System Overview
[High-altitude architectural overview of this subsystem]

## Local Interface & Invariants
- [Only when the root contains source files: symbols, invariants, and side effects cited from those files]

## Subdirectories & System Boundaries
- [Subdirectory Name]: [Relative link to an existing child contract, or ./subdir/SKILL.md] - [Summary of the child contract]

## Global Invariants
- [Constraints that cross component boundaries, drawn from child contracts]

## Global Side Effects
- [Shared resources, databases, or external integrations named by child contracts]

## System Verification
- Run: `[VerificationCommand]`
```

## Intermediate Blueprint

Use when `D` has no direct source and only groups child contracts.

```markdown
# [Directory Name]

## Overview
[Factual overview of the subdirectories grouped under this path]

## Subdirectories & Boundaries
- [Subdirectory Name]: [Relative link to an existing child contract, or ./subdir/SKILL.md] - [Summary of the child contract]
```

Link only to files that exist after this run. Use paths relative to the contract being written.
