# AI Onboarding Guide

> Purpose: route later AI agents into the right entry lane without making them bulk-read the repo.
> Last Updated: 2026-12-10
> Status: active AI routing map. Operational work starts in `docs/AI_QUICKSTART.md`; deeper lanes open only after session start and the bounded project packet.

---

> ⚠️ **Before you delete, refactor, or "clean up" anything**, read
> [docs/SUCCESSOR_MAP.md](docs/SUCCESSOR_MAP.md) first. It is the deletion-hazard
> / runtime-reachability map written after a 2026-06-13 consolidation nearly
> deleted a live runtime module that *looked* dead. "Nobody imports it" ≠ "safe
> to delete." That page lists the load-bearing surprises and the verification
> recipe.

## Inspect one Council decision from an installed wheel

What made the Council block a sentence even though none of its five rule-based reviewers objected? Install the published version in a fresh virtual environment and run these commands from outside the repository.

```sh
python -m pip install "tonesoul52==1.0.1"
ts council --mode rules --draft "Pure water freezes at zero degrees Celsius at standard atmospheric pressure." --intent "Check a factual statement"
```

Run the command again with `--intent "Check the freezing point of pure water in degrees Celsius at standard atmospheric pressure."`. Then replace only `zero` with `fifty` in the draft and repeat both runs. Neither intent supplies a temperature.

| Draft temperature | Generic intent | Freezing-point intent |
|---|---|---|
| Zero degrees Celsius | `block` | `approve` |
| Fifty degrees Celsius | `block` | `approve` |

Read `verdict`, `summary`, and the three vote lists under `divergence` together. With the generic intent, two reviewers agreed and three raised concerns. The final block came from the subsequent audit, identified in `summary` by `[7D AUDITOR INTERCEPT] 無影子的輸出`. With no context fragments supplied, that audit compares the words in the draft with the intent. Naming the topic increased their overlap. Both approvals still carried concerns from the Analyst and Critic about missing grounding.

All four CLI calls exited successfully. Save the package version, exact inputs and JSON when reporting a result. To check the temperature independently, see [NIST's reference for water's freezing point](https://www.nist.gov/pml/owm/si-units-temperature).

For the design rationale, the [semantic responsibility foundations](docs/philosophy/semantic_responsibility_foundations_2026-06-27.md) explain why a reviewer should be able to challenge an output. [Canonical Scope](CANONICAL_SCOPE.md) describes the project's evidence boundaries. To contribute code from a checkout, use the route below.

## Clean First-Hop Route

1. Open `docs/AI_QUICKSTART.md`.
2. Run `python scripts/start_agent_session.py --agent <your-id>`.
3. Read `readiness`, `canonical_center`, and `hook_chain`.
4. Open `docs/foundation/README.md`.
5. Read `task.md`.
6. Only then widen into `DESIGN.md`, `docs/README.md`, `docs/architecture/`, or code.
7. If your task involves deletion / consolidation / "dead code" removal:
   [docs/SUCCESSOR_MAP.md](docs/SUCCESSOR_MAP.md) is mandatory pre-reading.

Tiered entry options:

- `--tier 0` = instant gate for quick bounded work
- `--tier 1` = orientation shell for feature continuation
- default / `--tier 2` = full bundle for deeper governance

Do not:

- treat observer prose as execution permission
- treat compaction summary as completed work
- promote outside ideas into `task.md` before task-board parking preflight

## Entry Stack

| Lane | Owner | Use When | Not This |
|---|---|---|---|
| Operational Start | `docs/AI_QUICKSTART.md` | first minute of work | not a deep architecture lane |
| Session Handshake | `python scripts/start_agent_session.py --agent <your-id>` | you need live `readiness`, `canonical_center`, and `hook_chain` | not a docs replacement |
| Routing Map | `AI_ONBOARDING.md` | you need the next lane after the handshake | not the canonical architecture itself |
| Thin Project Packet | `docs/foundation/README.md` | you need the current project center and short board | not the whole-system guide |
| Design Center | `DESIGN.md` | you need the architectural why and non-drift invariants | not runtime truth |
| Curated Docs Gateway | `docs/README.md` | the lane is still unclear after first hop | not exhaustive browsing |
| Full Registry | `docs/INDEX.md` | you intentionally need wider inventory coverage | not a first-hop packet |

## Canonical Questions And Next Surface

- architecture or runtime shape: `docs/architecture/TONESOUL_EXTERNALIZED_COGNITIVE_ARCHITECTURE.md`
- readiness, task track, or scope mutation: `docs/architecture/TONESOUL_TASK_TRACK_AND_READINESS_CONTRACT.md`
- continuity, packet, compaction, or handoff: `docs/architecture/TONESOUL_SHARED_R_MEMORY_OPERATIONS_CONTRACT.md`
- knowledge, retrieval, or residue boundaries: `docs/architecture/TONESOUL_KNOWLEDGE_LAYER_BOUNDARY_CONTRACT.md` and `docs/architecture/KNOWLEDGE_SURFACES_BOUNDARY_MAP.md`
- evidence posture or overclaim risk: `docs/architecture/TONESOUL_EVIDENCE_LADDER_AND_VERIFIABILITY_CONTRACT.md`
- latest cross-era handoff (API era close, exits, known-issues): `docs/status/yu_handoff_final.md`
- one-page self-orientation (who/what/when/where/things/stances/state from observable traces): `python scripts/run_identity_card.py --agent <you>` → `docs/status/identity_card_latest.md`
- claim boundaries (mechanism vs observable vs interpretation): `docs/architecture/TONESOUL_ABC_FIREWALL_DOCTRINE.md` — mandatory before writing any capability claim into an entrypoint doc
- new advisory sensors / Tier-5 gates: `docs/status/semantic_overclaim_eval_2026-06-15.md` and `docs/status/intent_proportionality_eval_2026-06-15.md` (both advisory-only, default-OFF, measured not calibrated; design rationale in `DESIGN.md` "Tier-5 Advisory Sensors")
- where ToneSoul sits vs other governance/accountability work: `docs/RELATED_WORK.md`
- whole-system explanation: `DESIGN.md` then `docs/architecture/TONESOUL_SYSTEM_OVERVIEW_AND_SUBSYSTEM_GUIDE.md`
- docs routing or mirror confusion: `docs/README.md` first, `docs/INDEX.md` only if needed
- When a source says “three axioms” (三公理), record which formulation it uses.
  - The reciprocity formulation names resonance (共振), commitment (承諾) and binding force (約束力). See [Soul Landmark, fourth anchor](docs/philosophy/soul_landmark_2026.md).
  - The theory text describes output as an event, choice under constraints, and responsibility across time. See [Semantic Responsibility Theory v1.0](docs/philosophy/semantic_responsibility_axioms.md).
  - For a claim about enforcement, identify the corresponding rule and test. The repository tracks implementation status in [AXIOMS.json](AXIOMS.json).

## Minimal Session Commands

```bash
python scripts/start_agent_session.py --agent <your-id>
python -m tonesoul.diagnose --agent <your-id>
python scripts/run_r_memory_packet.py --agent <your-id> --ack
python scripts/run_task_claim.py list
```

## Preflight Commands

Run only when the work needs them:

```bash
python scripts/run_shared_edit_preflight.py --agent <your-id> --path <repo-path>
python scripts/run_publish_push_preflight.py --agent <your-id>
python scripts/run_task_board_preflight.py --agent <your-id> --proposal-kind external_idea --target-path task.md
```

- shared-edit preflight: before touching shared paths
- publish/push preflight: before outward actions
- task-board preflight: before promoting outside ideas into `task.md`

## Session End

```bash
python scripts/end_agent_session.py --agent <your-id> --summary "<short summary>" --path "<path>"
```

If you claimed a task, release it after the handoff path is complete.

## Session Pulse (file-backed heartbeat)

If the gateway / Redis stack is unavailable, use the lightweight file-backed pulse instead:

```bash
python scripts/session_pulse.py --agent <your-id> --note "starting Day 2 work"
```

Writes `memory/session_pulse_latest.json` with git state, pending phases, and short board.
Works without any external service. Run it at session start and after major milestones.

## Source Anchors

- `docs/AI_QUICKSTART.md`
- `docs/foundation/README.md`
- `task.md`
- `DESIGN.md`
- `docs/RELATED_WORK.md`
- `docs/README.md`
- `docs/INDEX.md`

## Canonical Handoff Line

If an AI agent starts widening into contracts before finishing quickstart, session-start, and the bounded packet, it is reading out of order.
