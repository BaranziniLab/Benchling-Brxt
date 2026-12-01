---
name: benchling-lab-notebook
description: "How to call BenchlingAgent's tools to read Benchling projects, registry records and entries."
---

# Calling BenchlingAgent

This skill says how to call the BenchlingAgent extension's tools. For the method itself, use the BAAM skill `laboratory-automation-planning`.

## Tools

- `benchling_status`: shows which targets are configured, their routes and which settings are present. It never shows a value and makes no network call.
- `benchling_get`: reads from a target. It sends `GET`, or `POST` on routes declared as reads, and is marked read only, so Biorouter's Smart approval runs it without asking.
- `benchling_write`: changes data on a declared write route. It is marked destructive, so Biorouter asks you before every call.

## Targets

| Target | Base URL | Credential | Reads | Writes |
| --- | --- | --- | --- | --- |
| `benchling` | `https://{BENCHLING_TENANT}.benchling.com/api/v2` | `BENCHLING_API_KEY` (basic) | GET `/**`, GET `/entries`, GET `/entries/*`, GET `/custom-entities`, GET `/custom-entities/*`, GET `/dna-sequences`, GET `/dna-sequences/*`, GET `/aa-sequences`, GET `/aa-sequences/*`, GET `/folders`, GET `/folders/*`, GET `/assay-results` | POST `/entries`, PATCH `/entries/*`, POST `/custom-entities`, PATCH `/custom-entities/*`, POST `/dna-sequences`, PATCH `/dna-sequences/*`, POST `/aa-sequences`, PATCH `/aa-sequences/*`, POST `/folders`, PATCH `/folders/*`, POST `/assay-results` |

## Rules

- Call `benchling_status` first. It shows which targets are configured and which
  settings are missing, without showing any value.
- Pass `path` relative to the target's base URL, for example `/projects`. Put
  query values in `query`, not in the path.
- A full URL is accepted only on the target's own host. The extension refuses any
  other host, so do not try to reach other services through it.
- Never put a credential in a tool argument. The extension attaches it.
- `benchling_write` changes data. Use it only for what the person asked for; Biorouter asks them to approve every call.
