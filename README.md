# BenchlingAgent

Read Benchling projects, registry records, notebook entries and assay metadata, and make writes that Biorouter asks you to approve. Your key goes only to your own tenant.

Current version: **0.2.0**

This is a Biorouter extension (a `.brxt` bundle) built on the BRXT adapter kit
1.0.0. Install it from BAAM in Biorouter, or from a file:

```bash
biorouter extension install dist/benchlingagent.brxt
```

## Tools

- `benchling_status`: shows which targets are configured, their routes and which settings are present. It never shows a value and makes no network call.
- `benchling_get`: reads from a target. It sends `GET`, or `POST` on routes declared as reads, and is marked read only, so Biorouter's Smart approval runs it without asking.
- `benchling_write`: changes data on a declared write route. It is marked destructive, so Biorouter asks you before every call.

## Targets

| Target | Base URL | Credential | Reads | Writes |
| --- | --- | --- | --- | --- |
| `benchling` | `https://{BENCHLING_TENANT}.benchling.com/api/v2` | `BENCHLING_API_KEY` (basic) | GET `/**` | POST `/entries`, PATCH `/entries/*`, POST `/custom-entities`, PATCH `/custom-entities/*`, POST `/dna-sequences`, PATCH `/dna-sequences/*`, POST `/aa-sequences`, PATCH `/aa-sequences/*`, POST `/folders`, PATCH `/folders/*`, POST `/assay-results` |

## Settings

| Variable | Required | Secret | Purpose |
| --- | --- | --- | --- |
| `BENCHLING_API_KEY` | yes | yes | Benchling API key |
| `BENCHLING_TENANT` | yes | no | Benchling tenant subdomain only, for example mylab for https://mylab.benchling.com |
| `BENCHLING_LOG_LEVEL` | no | no | Logging level |

## How it protects your credentials

- Each credential is attached only to requests for its own target's host. A full URL
  that names another host, a path starting with `//`, plain `http` and a redirect to
  another host are all refused, so a prompt that names a URL cannot move a key off
  the service it belongs to.
- Reads use `GET`, or `POST` on the routes declared as reads. Writes go through a
  separate tool that Biorouter asks you to approve every time, and only to declared
  routes.
- The extension never runs a local command. Use Biorouter's Developer shell for that.
- Credential values never appear in tool results, error messages or logs.

## Develop and release

```bash
uv sync
uv run python -m unittest discover -s tests -v   # contract tests and leak suite
uv run python scripts/build_brxt.py               # writes dist/benchlingagent.brxt and SHA256SUMS
uv run python scripts/version.py X.Y.Z            # moves every version string together
```

Push a tag `vX.Y.Z` equal to the manifest version to publish a release. The release
workflow refuses any other tag. Do not edit `src/benchlingagent/_kit/` or `tests/kit_testing/`:
they are vendored from the kit in the Biorouter repository
(`scripts/brxt-adapter-kit/`, documented in `docs/extensions/brxt-adapter-kit.md`).

## License

Apache-2.0. See `LICENSE` and `NOTICE`.
