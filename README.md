# BenchlingAgent

Read-only and confirmation-gated MCP access to Benchling projects, registry records, notebook entries, and assay metadata for scientific workflow review.

This repository follows the BioRouter `.brxt` extension convention used by `SPOKEAgent` and `UCSFOMOPAgent`: a root `manifest.json`, Python package under `src/`, and optional bundled skills under `skills/`.

## Tools

- `get_benchlingagent_status`: report configured environment variables without revealing secrets.
- `get_benchlingagent_request_plan`: explain whether an API request is read-only or requires explicit mutation approval.
- `call_benchlingagent_api`: call a platform API endpoint with write methods blocked unless `allow_mutation=true`.
- `summarize_benchlingagent_resource`: summarize a JSON export or API payload without making a network call.

## Configuration

| Variable | Required | Secret | Purpose |
|---|---:|---:|---|
| `BENCHLING_API_KEY` | true | true | Benchling API key |
| `BENCHLING_TENANT` | true | false | Benchling tenant subdomain, e.g. mylab for https://mylab.benchling.com |
| `BENCHLING_LOG_LEVEL` | false | false | Logging level |


## Build

```bash
uv sync
scripts/build_brxt.sh
```

The bundle is written to `dist/benchlingagent.brxt`.

## Install in BioRouter

```bash
biorouter extension install dist/benchlingagent.brxt
```

Add the required secrets with `--secret KEY=value` or configure them in the BioRouter UI.

## License

Apache-2.0. See `LICENSE`.
