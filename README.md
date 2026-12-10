# GitHub + Copilot Compliance Stack

A separate, fail-closed governance lane for GitHub-hosted work and GitHub Copilot-assisted changes. This repository defines controls and validation scaffolding; it does not confer authority on Copilot, prove organizational compliance, or alter settings in any other repository.

## Non-negotiable boundary

**Human owner → identity and scoped authorization → task/request → Copilot or other tools → reviewable proposal → independent checks → explicit human decision.**

Copilot may explain, draft, and propose. It cannot grant approval, merge, release, deploy, create credentials, or change policy by virtue of producing an answer. GitHub account permissions are capability, not task authorization. Evidence is not permission. Documentation or a green workflow is not proof that external controls are configured.

## Architecture

```mermaid
flowchart TD
  OWNER["Human / Device Owner"] --> ID["Identity & Ownership"]
  ID --> LEASE["Scoped, expiring authorization"]
  LEASE --> REQUEST["Intent / Task Envelope"]
  REQUEST --> COORD["Coordinator / Copilot proposal"]
  COORD --> HYD["Hydrate approved context"]
  HYD --> POLICY["Policy Gate"]
  COORD --> RISK["Risk Gate"]
  POLICY --> JUDGE["Independent validation / human review"]
  RISK --> JUDGE
  JUDGE -->|"Authorized scope only"| ROUTER["Owner-selected tools and providers"]
  JUDGE -->|"Denied / unclear"| QUAR["Visible quarantine"]
  ROUTER --> ORING["Lane isolation"]
  ORING --> SEPTIC["Untrusted input / output staging"]
  SEPTIC --> SAN["Sanitization"]
  SAN --> VALID["Independent checks"]
  VALID -->|"Pass"| EXEC["Bounded, reviewable operation"]
  VALID -->|"Fail"| QUAR
  EXEC --> WM["Waste / retry handling"]
  WM --> LOSS["Loss prevention"]
  LOSS --> RUNOFF["Runoff guardian"]
  RUNOFF --> DEHYD["Dehydrate / checkpoint"]
  DEHYD --> SEAL["Knowledge seal (integrity, not authority)"]
  SEAL --> PV["Owner-controlled private vault"]
  PV --> REHYD["Owner retrieval"]
  REHYD --> LEASE
  PV -->|"Explicit authorized share"| LV["Shared / living-room vault"]
  EXEC --> SCAR["Append-only audit evidence"]
  QUAR --> SCAR
  WM --> SCAR
  RUNOFF --> SCAR
  VALID --> SCAR
  SCAR --> AUDIT["Owner-visible audit"]
  SCAR --> VERIFY["Independent evidence verification"]
  VERIFY --> SEAL
  QUAR --> RECOVERY["Owner-visible recovery queue"]
  RECOVERY --> PV
  RECOVERY -->|"New explicit authorization"| COORD
  LEASE -->|"Expired or revoked"| STOP["Stop work / recover"]
  STOP --> DEHYD
  STOP --> SCAR
```

This diagram is a target architecture, not a claim that every component is implemented. Current repository enforcement is intentionally limited to the policy artifact and its static CI checks. The workflow does not contact providers, read private vaults, issue leases, or perform deployment.

## Repository contents

- `policy/github-copilot-controls.json` — versioned default-deny control contract and status vocabulary.
- `docs/architecture-and-control-boundaries.md` — trust boundaries, control mapping, and implementation status.
- `scripts/validate_controls.py` — dependency-free structural checks for required controls and CI restrictions.
- `tests/test_validate_controls.py` — regression tests for the validator.
- `.github/workflows/compliance.yml` — read-only CI on pull requests and manual dispatch.

## Source material and limitations

The source repository `AppelJr/Anthropic-compliance-stack` provides useful policy concepts, a Gate One memory record, a crawl-event SCAR JSON Schema, and a small `scar_sink.py` example. The uploaded ZIP contains additional lane, allowlist, and provenance material. The crawl-event schema is not a general GitHub/Copilot audit schema. The sink imports `ledger_append.EvidenceLedger`, which is not present among the inspected root files, so it is not treated as a verified, runnable persistence implementation. No source ZIP contents or claims are silently treated as verified controls here.

This lane preserves the source principles—owner sovereignty, no model authority, evidence distinct from permission, memory as opt-in, explicit denial, and no silent degradation—while keeping GitHub automation policy separate from runtime mode. See the architecture note for which properties are specified versus enforced.

## Run locally

```sh
python3 scripts/validate_controls.py
python3 -m unittest discover -s tests -v
```

A successful local or CI run means only that these repository-level structural checks passed for the checked-out revision. It does not establish branch protection, reviewer independence, identity assurance, device posture, secret scanning coverage, Copilot product configuration, durable SCAR storage, or regulatory compliance.

## Change discipline

Changes to controls require a reviewable diff, exact-revision validation, and human approval through the repository's configured review process. Keep permissions least-privilege. Never add provider credentials, private keys, personal data, or sensitive audit payloads to this repository or CI logs. External settings must be verified in GitHub and recorded as external evidence; do not infer them from YAML.
