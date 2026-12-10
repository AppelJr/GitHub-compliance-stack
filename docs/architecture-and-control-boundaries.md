# Architecture and Control Boundaries

**Status:** PROPOSAL_LOCAL_FIRST — 2026-12-09  
**Owner:** Derek Appel (Human Owner)  
**Router:** DevAssist420 (no authority)

## Purpose

Single shared skeleton for every provider compliance lane so a reviewer opens any lane and the paths are identical. The only variable is policy substance and the ownership-manifest entry.

## SILO Funnel Mapping

```
SILO
Ledger  <--+-->  Quarantine
     Wrap
      |
      V
Accept
Decline
Discuss
Finalize
SAVE | LOGS
     retrieve
      $   $
   Recovery
      ∞
Dehydrate ∞ ← REPMHL → ∞ hydrate
      ∞
    SCAR
  Envelope
  Rehydrate
DevAssist420
AI ML UL
  Vaults
Human Owner
```

| Funnel Stage              | Concrete Path / Mechanism                          |
|---------------------------|----------------------------------------------------|
| SILO                      | Lane root isolation                                |
| Ledger ↔ Quarantine       | `policy/` + `scar/audit/`                          |
| Wrap                      | `lanes/<id>.yaml`                                  |
| Accept / Decline / Discuss / Finalize | Human Owner + tulip card (explicit Accept required) |
| SAVE \| LOGS              | `scar/audit/append_only/`                          |
| Recovery                  | `scar/recovery/`                                   |
| REPMHL                    | dehydrate/hydrate via ownership-manifest + SCAR    |
| SCAR                      | `scar/registry/`                                   |
| Envelope                  | `provenance/`                                      |
| Rehydrate                 | `scripts/validate_controls.py`                     |
| DevAssist420              | Router / shredder only — no authority              |
| Vaults                    | Local AI ML UL vaults                              |
| Human Owner               | Terminal authority                                 |

## Non-Negotiable Boundaries

1. Human Owner is the only Accept authority.
2. DevAssist420 is router/shredder only — holds no authority of its own.
3. SCAR append before any durable state change.
4. Network off by default — explicit owner approval required for any external contact.
5. No silent cloud hydration.
6. One schema across all lanes — identical paths.
7. No blind GitHub action: pros/cons + explicit Accept required before any push, branch, or PR.

## Trust Flow

```
Human Owner
    ↓ (Accept)
ownership-manifest.json  (binding contract)
    ↓
lane policy  (github-copilot-controls.json / allowlist.json / …)
    ↓
validate_controls.py  (structural + schema presence only)
    ↓
scar/registry/  (append-only evidence)
    ↓
DevAssist420  (routes, does not decide)
```

## License

All lanes carry SOVEREIGNTY-LICENSE-2.2.3.  
COMMERCIAL-ROYALTY-SCHEDULE.md remains blank (per-deal only).

## Local-First Posture

- All validation runs offline first.
- CI workflow is read-only, no secrets, no provider contact without owner approval.
- Proposal artifacts originate on device; placement into shared repos requires explicit Human Owner Accept.
