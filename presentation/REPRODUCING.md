# Research validation and website builds

The saved experiment records refer to a fixed research tree. The maintained branch also includes interface copy, accessibility and publishing changes. Its original result files and seal records have not been rewritten. Reviewed workflow changes are recorded in `presentation/workflow-presentation-edits.json`.

## Validate the recorded research

From this repository, create an unused sibling checkout at the research revision:

```sh
git worktree add --detach ../specification-lens-research ea3f2b91c6abd15279a0f8cf7ca690ae68dcfa74
cd ../specification-lens-research
```

Follow that checkout's README for dependencies and the relevant validation commands. Saved-result checks and a new acquisition/model run are separate tasks; the original README describes their requirements. This keeps maintained workflow files out of a frozen-byte comparison.

## Build the maintained website locally

Use a separate clean checkout of the maintained revision:

```sh
git worktree add --detach ../specification-lens-site HEAD
cd ../specification-lens-site
```

Keep the maintained [presentation workflow](../.github/workflows/presentation-refresh.yml) open. Install its stated Python, Node and project dependencies, then follow its build-job `run` steps in order. The preparation step deliberately restores original research inputs in this disposable checkout; for some projects it also detaches that checkout to the research revision. Do not use it in a checkout containing personal edits.

The workflow verifies reviewed input hashes before restoring original bytes, runs the recorded checks, builds the site and applies the maintained presentation tools. Skip hosted configure/upload/deploy actions for a local preview. Serve the build directory named in the workflow's upload step with a local HTTP server.

The [published study](https://harsh23kashyap.github.io/specification-lens/) retains the original design as its default and links its other version separately. Only `presentation-refresh.yml` deploys this versioned site; retained legacy workflows validate their original inputs.
