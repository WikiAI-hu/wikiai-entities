# WikiAI.hu — manual source-first publication runbook

**Effective: 2026-12-20.** The previous automated HFCM JSON-LD mirror (v2) has been retired from scheduled publication. WordPress/WikiAI.hu is the primary source of truth; GitHub is a secondary, versioned snapshot. Do not enable a writing workflow for normal updates.

## Current publication scope

- Business profiles in the published WordPress Vállalkozások category: `entities/SLUG.md`, `entities/SLUG.jsonld`, `manifest.json`, `entities.md`.
- WikiAI.hu first-party publisher profile (/wikiai-hu/) is excluded from the external-business JSON-LD registry; see `wikiai/wikiai-hu.jsonld` and the [organizational runbook](wikiai-knowledge-mirror.md).
- Organizational pages, team and individual expert profiles: `wikiai/`.
- AI Percek episodes and transcripts: [podcast publication guide](../wikiai/podcasts/ai-percek/README.md).

The WordPress WikiAI GitHub Entity Sync plugin is inactive. The writing workflows `sync-deep-jsonld.yml`, `audit-official-jsonld.yml`, `sync-wikiai-knowledge.yml` and `sync-ai-percek.yml` are manually disabled. Their YAML, validation scripts, historical runs and commit history are retained. The former hourly and push-triggered schedules no longer publish content. Read-only discovery, machine-chain, lint and security audits may remain enabled.

## Manual update checklist

1. Edit/publish the canonical WordPress page and its scoped HFCM data first. Verify the published HTTPS canonical URL, status and rendered HEAD, not just the admin editor.
2. Select the affected published record(s). Update Markdown from the actual public source; keep stable WordPress post IDs, canonical URLs, roles, explicit boundaries and verified provenance. Do not publish drafts or private information.
3. For JSON-LD, parse the relevant public HFCM scripts, check their contexts, Article/business or Person/organization relationships, unique node IDs, references, graph depth and publisher identity. When a page uses separate compatible @graph blocks, a single JSON-LD snapshot may combine them only if every source node is preserved and IDs do not conflict. Do not normalize away valid legacy identifiers or invent data. External @id references can be intentional.
4. Compare the candidate with the previous snapshot and the live source. Keep all source nodes, verify the expected changes, and use an appropriate Rich Results Test or Schema.org validator when needed. A syntactically valid graph is not proof of Google eligibility or ranking.
5. Update only the affected files and indexes. For a business JSON-LD record, update its exact UTF-8 byte SHA-256, canonical source URL, graph node count and verification date in `jsonld-sync-manifest.json`; this registry is read by the virtual llms.txt machine discovery layer. Record the manual publication mode and source script IDs where available. Do not add a checksum until the candidate has been verified against the source. Keep the existing Markdown-based inventory structure and stable paths.
6. Review a diff, validate JSON syntax and source-node parity, then publish the coherent changes together in a non-destructive commit. Re-read the committed files from GitHub and verify the checksums; confirm canonical links and public machine discovery after caches converge. Use Google Search Console for the canonical WikiAI URL when appropriate, not the GitHub copy.
7. For an unavailable source, a conflicting identity, inexplicable graph shrinkage, incomplete source or unexpected changed hash: stop and retain the last verified snapshot. Flag withdrawn records for review, not silent deletion.

## Inventory, checksums and historical reports

- `manifest.json` is the published entity inventory; `publication_mode: manual` explicitly describes the current policy. Its previous `generator` and `last_updated` describe the last automated source inventory, not current freshness. `last_manual_publication_at` records the subsequent editorial publication.
- `jsonld-sync-manifest.json` is the verified JSON-LD registry; despite its historical filename, it is maintained manually from the effective date. Older entries retain their original hashes and verification dates until actually reverified and republished.
- `jsonld-sync-status.json`, `wikiai/knowledge-sync-status.json` and other previous automation reports are historical last-successful-run evidence, not current coverage or freshness guarantees. Do not rewrite these reports to fabricate a new successful job.
- WordPress-side HFCM/LLM Markdown/machine HTML generation and virtual llms.txt discovery are separate from GitHub writing; preserve these services. See [production machine layer](wikiai-machine-hfcm-llms-runbook.md).
- The old validators and their test suites may be consulted or used offline against a read-only candidate; do not activate their writing workflows.

## Identity rules

Keep source-defined canonical identities and valid compact JSON-LD prefixes. Older profiles may legitimately use own-domain IDs, WikiAI business IDs or restaurant IDs. Preserve the actual relationships: a legacy Article without a WebPage is acceptable only if the matching canonical mainEntityOfPage and its uniquely named business can be verified. Resolve real identity changes at the canonical source, not by global replacement of URLs in the repository. Never invent Google CID, KGMID, Place IDs, ratings, certifications, prices, authority or third-party evidence.

The active personal domain is not retired. Preserve the stable WikiAI Person identifier and documented identity links to the active personal-domain Person. See [historical migration and current identity policy](retired-domain-migration.md). Maintain first-party expert and organizational boundaries and independently check roster completeness.

## Manual publication — 2026-12-20: Debreclean

[Canonical live profile](https://www.wikiai.hu/debreclean-ingatlankezeles-es-takaritas-debrecenben/) (WordPress #2405) · [Markdown](../entities/debreclean-ingatlankezeles-es-takaritas-debrecenben.md) · [JSON-LD](../entities/debreclean-ingatlankezeles-es-takaritas-debrecenben.jsonld)

The published HEAD contained two source scripts: `wikiai-debreclean-rich-results` (2 nodes) and `wikiai-debreclean-entity-graph` (50 nodes). Both shared the Schema.org context. The new JSON-LD snapshot merges their @graph arrays without changing any source node, preserving 52 unique @id values, Article, BreadcrumbList, the Debreclean LocalBusiness and all 12 Service nodes. The source business ID is `https://www.debrecentakaritas.hu/#business`. The current registry records the exact SHA-256 and manual provenance. This is a source-copy verification, not a new Google validation result.

## Historical configuration (retired)

The original automation consisted of `.github/scripts/sync-deep-jsonld.py`, its regression tests, `.github/workflows/sync-deep-jsonld.yml`, hourly checks and manifest-triggered updates. On 2026-10-17, 17 published external businesses were mirrored with zero blocking synchronization errors. The last successful automatic run remains separately recorded and its [Actions history](https://github.com/WikiAI-hu/wikiai-entities/actions/workflows/sync-deep-jsonld.yml) remains available. The earlier runbook and all past versions remain in Git history. Do not treat historical instructions, warnings or dates as live operational state.
