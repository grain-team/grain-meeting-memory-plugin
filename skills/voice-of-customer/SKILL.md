---
name: voice-of-customer
description: Synthesize patterns across multiple customers using Grain meetings and, when connected, support conversations or customer email. Use for questions about what customers are saying, emerging workflows, needs, feature requests, confusion, bugs, churn signals, topic analysis, or a weekly customer-insights digest. Use where-things-stand instead for one account.
argument-hint: "<topic, time window, or weekly digest>"
---

# Voice of Customer

Turn customer conversations into a defensible cross-customer evidence report. Grain is the primary source; connected support and email sources are optional enrichment.

Read first, from this plugin's root directory (two levels above this `SKILL.md`):
- `references/customer-research.md` — source collection, deduplication, categories, trends, report structure
- `references/retrieval.md` — Grain retrieval
- `references/evidence.md` — quotations, denominators, confidence, coverage honesty

## Workflow

1. Select the mode: topic analysis, signal scan, or weekly digest. Resolve the time window and state its exact dates.
2. Inventory available sources. Query Grain. Use support or email only when connected; do not block on unavailable optional sources.
3. Collect targeted customer-facing evidence and build the evidence ledger. Exclude internal discussion unless it contains the customer's own words.
4. Deduplicate by customer and concept before counting. Spot-check the three highest-frequency findings against source IDs.
5. Synthesize the findings with unique-customer denominators, exact quotes when available, `Explicit` or `Inferred` labels, source links, and disclosed coverage gaps.
6. Compare to a previous report only when one is accessible. Otherwise mark the report as a baseline.
7. Return the report in chat. Save, post, message, or schedule it only after explicit confirmation.

Do not turn one account into a market pattern. Do not treat repeated mentions by one customer as several customers. Keep evidence separate from interpretation and recommendations.
