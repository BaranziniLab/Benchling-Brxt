# Benchling

A Biorouter extension for Benchling.

Read Benchling projects, registry records, notebook entries and assay metadata, and make writes that Biorouter asks you to approve. Your key goes only to your own tenant.

Current version: **0.2.2**

This is a Biorouter extension (a `.brxt` bundle) built on the BRXT adapter kit
1.1.0. Install it from BAAM in Biorouter, or from a file:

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
| `benchling` | `https://{BENCHLING_TENANT}.benchling.com/api/v2` | `BENCHLING_API_KEY` (basic) | GET `/**`, GET `/entries`, GET `/entries/*`, GET `/custom-entities`, GET `/custom-entities/*`, GET `/dna-sequences`, GET `/dna-sequences/*`, GET `/aa-sequences`, GET `/aa-sequences/*`, GET `/folders`, GET `/folders/*`, GET `/assay-results` | POST `/entries`, PATCH `/entries/*`, POST `/custom-entities`, PATCH `/custom-entities/*`, POST `/dna-sequences`, PATCH `/dna-sequences/*`, POST `/aa-sequences`, PATCH `/aa-sequences/*`, POST `/folders`, PATCH `/folders/*`, POST `/assay-results` |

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

## Provenance and credits

<!-- Generated from provenance.json by the Biorouter BRXT adapter kit. Do not edit by hand: scripts/build_brxt.py refuses a section that differs (PV17). -->

Made by the Baranzini Lab (Wanjun Gu, UCSF).

Original work of the Baranzini Lab.

### Sources

| Source | Version or commit | Licence | Credit and people | Use and what |
| --- | --- | --- | --- | --- |
| [FastMCP](https://github.com/PrefectHQ/fastmcp) | version 4.2.3 | Apache-2.0 | Prefect | installed as a dependency: Python dependency: the MCP server framework the adapter runs on |
| [HTTPX](https://github.com/encode/httpx) | version 0.28.1 | BSD-3-Clause | Encode OSS Ltd | installed as a dependency: Python dependency: the HTTP client the kit's safe_http sends every request with |
| [Pydantic](https://github.com/pydantic/pydantic) | version 2.13.4 | MIT | Pydantic Services Inc. and individual contributors | installed as a dependency: Python dependency: the schemas of the tools' arguments |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | version 2.3.0 | MIT | Anthropic, PBC | installed as a dependency: Python dependency: the MCP types (mcp.types) the kit's tools return and annotate; FastMCP installs it |

### Data and services

| Data or service | Kind | Provider | Terms | How it is used | Citation |
| --- | --- | --- | --- | --- | --- |
| [Benchling REST API v2 on your tenant](https://www.benchling.com) | service | Benchling | The public Benchling Terms of Service (effective March 27, 2026) distinguish free offerings and Sites from paid Enterprise Tenant Accounts governed by separate written agreements. Separate account and enterprise agreements were not reviewed. API-specific applicability remains unverified. | read at run time |  |

### Earlier versions

| Idea | Credit and people | What it shaped | Citation |
| --- | --- | --- | --- |
| [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | K-Dense Inc. | the choice of service for version 0.1.0 followed K-Dense's skill list one for one (its benchling-integration skill) | Timothy Kassis, Vinayak Agarwal, Yuhuan He, Darshil Patel and Aubrey M. Brueckner. Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents. arXiv:2609.00065 (2026). doi:10.48550/arXiv.2609.00065 |

### Contributors

- Wanjun Gu, Baranzini Lab, UCSF: author

The copyright lines and licences of the components above are in `NOTICE`.

Curated and organized by Wanjun Gu, Baranzini Lab, UCSF.

## License

Apache-2.0. See `LICENSE` and `NOTICE`.
