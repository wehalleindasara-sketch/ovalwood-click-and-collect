# Pipeline and way back

## Current process and proposed pipeline

Kofi's current release process is manual: at about 21:00 on Sunday he copies the folder to the server, types database SQL by hand if required, restarts the application and opens the home page on his phone. He has no saved previous version and does not know whether the tests still run.

| Gate | What it does | What it prevents | Actual duration / evidence |
|---|---|---|---|
| Install pinned dependencies in a clean environment | Recreates the build environment | Missing or drifting dependencies | 5 s, [run 1](https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/actions/runs/52959499868) |
| Run automated unit and route tests | Checks business rules and routes | Known functional regressions | Under 1 s for 2 tests (shown as 0 s; job 10 s, whole run 17 s), [run 1](https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/actions/runs/52959499868) |
| Static checks and dependency review | Checks code quality and package risks | Avoidable defects and known vulnerable dependencies | Not built yet |
| Build a versioned container image | Packages the tested application | Differences between local and deployed environments | Not built yet |
| Deploy to staging and run smoke tests | Checks startup and key journeys | Broken package reaching production | Not built yet |
| Approved production deployment and post-deploy smoke test | Releases and checks the live service | Unreviewed or failed release going unnoticed | Not built yet |

- **Workflow URL:** https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/actions/workflows/check.yml
- **Green run:** https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/actions/runs/52959499868
- **Red run and repair:** [Red run](https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/actions/runs/52963447197). The new test failed with `assert 200 == 409`, because the app accepted a seventh order for the same collection time. GitHub blocked the merge. Repair: `place()` now counts the orders for the same shop and time and refuses the seventh with code 409. [Green run](https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect/actions/runs/52964647802).
- **Live application:** [Add actual deployed URL]
- **Secrets:** Keep deployment and message-service keys in the cloud secret store or GitHub Actions encrypted secrets. Do not commit them to the repository, container image or logs.
- **Build once:** Build one immutable image identified by commit or version, test that image and promote the same image to production. Rebuilding separately could produce a different artefact from the one that passed tests.

## Way back

Keep the previous known-good image available. Use backward-compatible database migrations and take a verified backup before a risky migration. Rolling back application code does not automatically reverse database changes.

| Time | What happened | Version | Checked by |
|---|---|---|---|
| [Actual time] | New version released | [Version/commit] | [Name] |
| [Actual time] | Problem detected by [alert/test/customer report] | [Version] | [Name] |
| [Actual time] | Rollback decision made | [Version] | [Name] |
| [Actual time] | Previous version restored | [Previous version] | [Name] |
| [Actual time] | One test order and ready-status journey checked | [Previous version] | [Name] |

**Database approach:** Prefer additive migrations: add a nullable column first, deploy code that supports both old and new schema, backfill data, then remove old fields only in a later release. Do not combine a destructive schema change with an application release that still needs the old schema.

**How this would prevent a repeat of the 11 October incident:** The pipeline should run tests and a migration check before production. The deployment should verify that the telephone-number column exists and run a smoke test. If the migration or smoke test fails, stop the release and keep the previous version live.

**README handover test:** Ask a new team member to follow the README without verbal help. Record the exact step where they stop and improve the instructions. Result: [to complete].
