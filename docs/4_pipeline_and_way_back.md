# Pipeline and way back

## Current process and proposed pipeline

Kofi's current release process is manual: at about 21:00 on Sunday he copies the folder to the server, types database SQL by hand if required, restarts the application and opens the home page on his phone. He has no saved previous version and does not know whether the tests still run.

| Gate | What it does | What it prevents | Actual duration / evidence |
|---|---|---|---|
| Install pinned dependencies in a clean environment | Recreates the build environment | Missing or drifting dependencies | Add duration from a real Actions run |
| Run automated unit and route tests | Checks business rules and routes | Known functional regressions | Add duration and run URL |
| Static checks and dependency review | Checks code quality and package risks | Avoidable defects and known vulnerable dependencies | Add duration and run URL |
| Build a versioned container image | Packages the tested application | Differences between local and deployed environments | Add duration and image tag |
| Deploy to staging and run smoke tests | Checks startup and key journeys | Broken package reaching production | Add duration and staging evidence |
| Approved production deployment and post-deploy smoke test | Releases and checks the live service | Unreviewed or failed release going unnoticed | Add duration and live URL |

- **Workflow URL:** [Add actual GitHub Actions workflow link]
- **Green run:** [Add actual successful run link]
- **Red run and repair:** [Add actual failed run link, explain failure and fix]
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
