# Customer Research Playbook

Use this playbook for patterns across multiple customers. Single-account status belongs to `where-things-stand`.

## Choose the mode and window

- **Topic analysis:** investigate the topic and window the user names; default to 30 days.
- **Signal scan:** find emerging workflows, needs, requests, confusion, and bugs; default to 30 days.
- **Weekly digest:** cover the prior 7 days.

State the exact dates.

## Inventory available sources

Grain is the primary source. Use connected support or email sources as optional enrichment. Never block the analysis because an optional source is missing or times out. Report every source queried and every coverage gap.

Analyze only customer-facing material. Exclude internal discussion unless it contains a customer's quoted or forwarded words. Use Grain workspace identities and participant data to separate colleagues from customers.

## Collect targeted evidence

Do not pull an entire source in one unfiltered query.

For Grain, combine:

- Broad semantic searches for product feedback, feature requests, frustration, workflows, positive outcomes, churn, pricing, and integrations.
- Topic-specific searches derived from the user's question.
- Meeting notes for relevant meetings.
- Full transcripts for only the highest-signal meetings or exact quotes.

For optional support and email connectors, run several targeted searches for bugs, requests, confusion, workflows, positive signals, and churn. Read the full conversation only for relevant matches. Ignore bots, automated messages, and internal-only threads.

Cap the initial set and state the cap. A useful default is the 30 most relevant customer interactions across sources.

## Build an evidence ledger

For every candidate signal, record:

- Customer and company.
- Date and source type.
- Source link or stable identifier.
- One exact quote when available.
- The underlying concept.
- Category.
- Signal strength: `Explicit` or `Inferred`.

Do not count a paraphrase as a quote.

## Deduplicate before counting

Count unique customers, not mentions. Match customers by email, company, or resolved Grain identity. If one customer raises the same concept in several sources, count that customer once and retain all supporting sources.

Group synonymous descriptions under one concept. Preserve meaningful differences instead of creating a vague umbrella theme.

Spot-check the top three frequency counts against their underlying source IDs before reporting them.

## Categories

Use these categories when they help:

1. Workflows.
2. General needs.
3. Feature requests.
4. UX confusion.
5. Bugs and performance.

Drop empty categories for an ad-hoc analysis. Keep them and write "No signals found" in a formal weekly digest.

## Compare trends only with evidence

When a prior report is accessible, match concepts rather than titles and classify them as `New`, `Growing`, `Steady`, `Declining`, or `Resolved`. Report the previous and current unique-customer counts.

Without an accessible prior report, label the findings `Baseline`. Do not infer week-over-week movement from memory.

## Report structure

Lead with:

- Time window.
- Sources queried and unavailable.
- Number of interactions reviewed.
- Number of unique customers represented.
- Three to five important findings.

For each finding include a short title, description, exact representative quote when available, `Explicit` or `Inferred`, unique-customer count with source breakdown, trend label when supported, and compact source links.

Separate evidence from interpretation. Do not recommend a product decision unless the user asks; if asked, label the recommendation and its uncertainty.

Return the report in chat. Save, post, message, or schedule it only after an explicit request.
