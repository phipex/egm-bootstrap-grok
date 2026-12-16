# Discovery, pruning, and partitioning

Read this file before scoping the tree. Do not run recursive `find` or `ls -R`.

## Breadth-first discovery

Map `path` with a queue, one directory level at a time. Skip symlinks. Skip hidden and generated directories: `.git`, `.antigravity`, `node_modules`, `venv`, `.venv`, `dist`, `build`, `third_party`. Skip paths matched by `.gitignore` or `.egmignore` at the target root. Record build manifests when you see them: `package.json`, `Cargo.toml`, `go.mod`, `pyproject.toml`, `*.sln`, `*.csproj`, `Makefile`, `BUILD`, `BUILD.bazel`.

Count directories before pruning. If the count is greater than 15, stop and ask one single-select question. Wait for the answer.

Question: "The target directory tree contains more than 15 subdirectories. This is a large execution scope: up to 5 parallel workers, and at least one scout per code directory (one per ~1,500 lines of source). Do you want to proceed with full-tree bootstrapping?"

Options: "Yes, proceed with full tree bootstrapping"; "No, abort execution".

If the answer is no, stop. Do not spawn workers.

## Source extensions

Count a file as source when its extension is one of:

- Systems: `.c`, `.cc`, `.cpp`, `.cxx`, `.h`, `.hh`, `.hpp`, `.rs`, `.go`, `.zig`, `.lean`, `.f`, `.f90`, `.f95`, `.f03`, `.f08`, `.hs`
- Managed: `.java`, `.kt`, `.scala`, `.cs`, `.razor`, `.cshtml`, `.fs`, `.vb`
- Scripting: `.py`, `.rb`, `.php`, `.lua`, `.sh`, `.bash`, `.ps1`, `.psm1`, `.psd1`, `.r`, `.R`, `.ex`, `.exs`
- Web and mobile: `.ts`, `.tsx`, `.js`, `.jsx`, `.mjs`, `.cjs`, `.swift`, `.m`, `.dart`
- Schemas: `.sql`, `.proto`, `.graphql`, `.gql`, `.thrift`, `.prisma`
- Infra: `.tf`, `.hcl`, `.cue`

Do not count manifests, lockfiles, fixtures, docs, `.csv`, `.tsv`, or `.parquet` as source.

## Pruning

Drop a directory named `tests`, `testing`, or `testdata`, and a directory whose files are only tests (`*_test.*`, `*Test.*`, `test_*.*`, `*.spec.*`). Drop a directory that has neither direct source nor a kept descendant. Keep an empty intermediate directory when a descendant has source. The pruned set is what later steps count.

## Verification command

Inspect the target repo root, then the nearest ancestor manifest of each directory:

- `package.json`: `npm test`, or `pnpm test` / `yarn test` when that runner is declared
- `Cargo.toml`: `cargo test`
- `go.mod`: `go test ./...`
- `pyproject.toml`, `pytest.ini`, or `setup.py`: `pytest`
- `*.sln`, `*.slnx`, or `*.csproj`: `dotnet test` on the nearest project file
- `Makefile`: `make test`
- `BUILD` or `BUILD.bazel`: `bazel test //[package_path]/...` or `bazel test //[package_path]:all`

Never record `//[package_path]...`, `//[package_path]:...`, or a bare `...`. Record `bazel run` only for an explicit runner target. If no manifest exists, leave the command empty.

## Adaptive depth partitioning

Use this only when the pruned directory count is greater than 5, and only after the 15-directory answer was yes when that gate applied.

Start at depth 1. Collect nodes at that depth.

- 3 to 5 nodes: those nodes are the partition roots.
- Fewer than 3: increase depth, stop at 3.
- More than 5: keep the 3 or 4 largest branches as their own partitions and combine the smaller branches into one fallback subtree.
- Depth 3 and still fewer than 3 nodes: use the immediate children of `path`, or run the tree sequentially in the root agent.

Spawn at most 5 workers, in parallel, on the shared checkout. Partitions must not share files. Do not use a worktree or a cloud environment.
