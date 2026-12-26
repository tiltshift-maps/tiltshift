# Releasing a prepared change

GitHub automatically prepares eligible model PRs, including contributions from forks, with zero live traffic. For an eligible site PR from a writer, GitHub tests the merge and prepares the static site. Staging uses Worker code and deployment tools from the current main branch. Changes to those Worker inputs, dependencies or tile configuration use the regular release path.

**Ready to ship** in the bot comment means a staged version exists for the displayed main revision. A writer can tick **Release to tiltshiftmaps.com** after reviewing the named commit. That one action authorizes testing, merging and production activation. If a new commit arrives, review the new revision before releasing. A writer can also release before staging completes. Allow time for the remaining work.

### When two PRs edit a workflow

The release token can reuse [a workflow already on a branch in this repository](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps#available-scopes). If Git merges two edits to the same workflow, the combined file can be new even when there is no conflict. The plan checks the path and file contents before building. If it stops here, merge main into the PR branch, push the combined file to this repository and review the updated commit before checking the box.

## Preparing an outside contribution

For contributors without write access, the bot accepts up to 100 standard model and metadata paths. A separate Ubuntu service runs the recipe with a clean environment and private checkout. A fresh job validates the files and stages the catalog using the publisher from main. The authorship check verifies up to 12 standalone lots concurrently and keeps the original registry order. Approval still requires a writer.

Review the full diff, including the model recipe. To retry preparation manually for a reviewed fork model, use the upstream repository, PR number and full commit ID.

```sh
gh workflow run release.yml --ref main -f operation=stage -f fork_model=true \
  -f pull_request="$PR_NUMBER" -f head="$REVIEWED_SHA"
```

This uploads immutable assets and a zero-traffic version. Production still requires approval. Use separate PRs for model and application changes.

## Reading a release time

For a prepared checkbox, open the **Release checkbox** run and its **publish** job. One GitHub-hosted runner checks the approval and promotes the signed version under the shared release lock. An early click or an outdated base uses the **Release** workflow. Its publish job takes the same lock. A later refresh of other pull requests runs outside the lock.

The publish job summary measures from the GitHub checkbox edit. It includes runner startup, queueing and any automatic retries. The first time ends when Cloudflare acknowledges activation. The second includes confirmation from the public site and the authorship ledger. Allow for further edge propagation and final checks of records and share images. Direct manual workflow runs without a checkbox timestamp omit the timing summary.

If the staged parent or deployment changed, expect a new plan. A changed PR requires fresh approval. If a release failed after merging, inspect the publish log and the live revision at `/api/authorship/head` before rerunning failed jobs. Never force a replacement of main.

For a bulk release dispatched with a reviewed archive, an automatic retry carries the original `bulk_review` digest for that PR and commit. A new build checks the archive again. A checkbox edit cannot supply or change the digest.

## Timed PR checks

Open **Checks** on the PR and look for the numbered **Release /** rows. Each row links to its Actions attempt. The timer starts when the phase is requested. GitHub displays elapsed time while it runs. The completed check includes the duration in its title.

For a model, follow validation, the model build, verification, tile preparation, site generation, attribution verification, staging and readiness. A release adds the wait for a slot, merge, activation and live verification. Code PRs only show applicable phases. Setup and artifact transfer are included. A prepared checkbox reports the initial queue and startup time once the protected runner starts. A refreshed build that reuses an artifact keeps the original build result.

The required **Release queue** gate still applies only to the verified merge commit. The numbered checks are informational. A neutral result can mean a newer revision displaced a preparation. Confirm the current **Ready to ship** comment before clicking. See the linked run for failures, retries or work shared with another approved PR.
