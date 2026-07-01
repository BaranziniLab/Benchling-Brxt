---
name: benchling-lab-notebook
description: Use BenchlingAgent when working with Benchling platform data, API resources, provenance, or reproducibility checks from inside BioRouter.
license: Apache-2.0
user-invocable: false
---

# BenchlingAgent Skill

Use this extension to inspect Benchling entities without copying credentials into chat. Mutating requests are blocked unless the user explicitly passes allow_mutation=true.

## Operating rules

- Start with `get_benchlingagent_status` to confirm whether credentials and base URLs are configured.
- Use `get_benchlingagent_request_plan` before any endpoint that may create, update, launch, upload, or delete a resource.
- Prefer read-only `GET` requests through `call_benchlingagent_api` while exploring.
- Do not pass `allow_mutation=true` unless the user has explicitly approved the exact operation, target resource, and expected side effect.
- Preserve platform IDs, versions, owners/authors, timestamps, and URLs in any report.
- Never print API tokens, passwords, bearer headers, or session cookies.

## Useful starting endpoints

- `/projects`
- `/registry-entities`
- `/entries`
