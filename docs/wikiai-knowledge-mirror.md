# WikiAI.hu — manual organizational knowledge mirror

**Current policy since 2026-12-20:** [manual source-first publication](jsonld-sync-system.md). Both the organizational knowledge and first-party JSON-LD writing workflows are disabled. Earlier automation below is described only as historical implementation.

**Source of truth:** published WordPress pages at https://www.wikiai.hu/.
**GitHub:** secondary public Markdown and knowledge indexes.

## Why this exists

The older WordPress plugin **WikiAI GitHub Knowledge Sync 0.1.3** had an obsolete fixed staff mapping: former WordPress page #145 remained in its admin list and generated knowledge manifest after the page no longer existed. It did not dynamically add the published Simon Imre profile (#1334) to its person list.

The former replacement GitHub Actions job read the public WordPress REST list of **published pages** and derived its roster from actual published /szakertok/SLUG/ person pages. For manual publication, review that same published roster; add new profiles and review withdrawn profiles in the index/manifest without silently deleting existing snapshots. Never invent nonpublic people.

## Mirrored content

Core organizational Markdown (5 published pages):

- wikiai/services.md - WordPress #101
- wikiai/pricing.md - WordPress #202
- wikiai/about.md - WordPress #21
- wikiai/team.md - WordPress #22
- wikiai/contact.md - WordPress #23

Published people (manual review):

- wikiai/people/SLUG.md for each published expert profile at /szakertok/SLUG/
- wikiai/manifest.json - manually reviewed published pages/person list
- wikiai/index.md - manually maintained staff/partner links
- wikiai/knowledge-sync-state.json - legacy tracked SHA-256 checksums from prior automation
- wikiai/knowledge-sync-status.json - historical automation audit and orphan report

For manual publication, retain unchanged Markdown byte-for-byte. Convert only changed public rendered WordPress content, preserve source roles and identifiers, and review the diff. Git history retains earlier versions. An unexpected hash or identity change requires a fresh verified source read; if validation fails, keep the existing mirror.

## Publication schedule

There is no automatic publishing schedule. The former hourly, push-triggered and manually dispatched writing workflow is disabled. Publish only source-checked changes initiated by the editor together with the affected manifest/index. The former GitHub job used a scoped repository token and did not store WordPress write credentials.

## Separation and safety

- **WikiAI GitHub Entity Sync is now inactive**; the separate business Markdown, JSON-LD and root inventory are maintained manually.
- **WikiAI GitHub Knowledge Sync is a different plugin.** Its WordPress-side HTML/Markdown link discovery and root-manifest repair are not recreated by the GitHub-only job. Evaluate these features before deactivation.
- Keep organizational updates separate from the business entities/ folder.
- First-party JSON-LD files are reviewed independently against their live HFCM sources; do not replace them with Markdown-derived inferred graphs.
- Missing core WordPress pages and incomplete REST inventories block an incomplete publication.
- Review unpublished/deleted people before changing index/manifest; flag orphan Markdown rather than deleting it silently.

## Verified migration (2026-10-17)

The 5 core pages and all 3 then-published expert profiles were confirmed. Knowledge manifest/index include Várhelyi Csanád, Várhelyi Viktória and Simon Imre. The former page #145 is absent from the published WordPress inventory and from the current knowledge manifest/index.

The legacy plugin was **not** deactivated by the repository migration; this runbook does not claim replacement of WordPress-side HTML discovery.

## Pre-publication validation

The shared `.github/scripts/validate-wikiai-knowledge.py` guard verifies all five core page mappings, unique WordPress IDs and Markdown paths, canonical URL and source ID parity, expert-role and index consistency, and the published phone priority. Use those same source-parity checks before a manual commit; the former job ran them before its push. Unknown profile roles default to `professional_profile` unless the published source explicitly documents a partnership. This does not change the existing verified staff or partner identities.

## Current expert mirror enrollment (2026-12-03)

Dr. Olajos József (#2388) is now included in the published personnel inventory, with an external-professional-partner role derived from the WordPress profile. The canonical profile, Markdown mirror and validated first-party HFCM JSON-LD mirror are distinct representations of the same published profile:

- https://www.wikiai.hu/szakertok/dr-olajos-jozsef/
- [Markdown](../wikiai/people/dr-olajos-jozsef.md)
- [JSON-LD](../wikiai/people/dr-olajos-jozsef.jsonld)

The 2026-12-03 knowledge snapshot includes five core pages and four published people. Internal profiles precede external profiles; stable WordPress page-ID order follows for the remaining profiles. Non-published profiles are excluded even if an unexpected REST response contains them.

**Source parity:** a successful mirror run proves the graph was copied from the validated public HFCM source. It does not prove that the team HFCM source includes every current professional partner. The first-party audit reports roster coverage separately; missing persons, role differences or legacy identifiers require review of the canonical team graph. A warning must never be repaired by rewriting the generated mirror alone.

## Monitoring

- [Historical writing workflow runs](https://github.com/WikiAI-hu/wikiai-entities/actions/workflows/sync-wikiai-knowledge.yml)
- [Historical knowledge audit](https://github.com/WikiAI-hu/wikiai-entities/blob/main/wikiai/knowledge-sync-status.json)
- [Knowledge manifest](https://github.com/WikiAI-hu/wikiai-entities/blob/main/wikiai/manifest.json)
- [Knowledge index](https://github.com/WikiAI-hu/wikiai-entities/blob/main/wikiai/index.md)

Canonical search-engine URLs remain the live WordPress pages, not GitHub Markdown links.


## HTML HEAD Markdown discovery (2026-10-17)

After uninstalling the old Knowledge Sync WordPress plugin, the corresponding site-side link discovery was moved to **Code Snippets #128: WikiAI - Global GitHub Markdown Head Discovery**, version 1.1.0. The implementation is maintained privately in WordPress and is not published in the public knowledge mirror. The live link-discovery behavior and its public audit remain unchanged.

- Published organizational pages #101, #202, #21, #22 and #23: GitHub mirror alternate links to their fixed Markdown files.
- All published expert profiles under /szakertok/SLUG/: dynamically generated GitHub mirror alternate links to wikiai/people/SLUG.md.
- Published companies in category #8: the existing WordPress WikiAI entity discovery layer retains its own correct GitHub mirror links. #128 **does not** duplicate those links. WikiAI first-party profile #637 is the exception covered by #128.
- Code Snippets #123 (older manual team + Simon Imre Markdown link) was deactivated to prevent duplication and remains available for rollback.
- Code Snippets #17 (own-domain Markdown eligibility) remains active, as does the LLM Markdown plugin. The own-domain per-company .md link is a separate representation; this document does not assert that every organizational page has an own-domain per-page .md endpoint.
- WP Super Cache was cleared after code changes.

**Verification:** GitHub Actions [Audit live WikiAI HTML Markdown links](https://github.com/WikiAI-hu/wikiai-entities/actions/workflows/audit-markdown-discovery.yml) downloaded live public HTML and checked each linked GitHub Markdown alternate in the HEAD. The first clean audit passed **26 of 26 published pages** with exactly one matching per-page GitHub Markdown link; no duplicate same-destination alternates. A scheduled daily audit helps detect future regressions.

WordPress HTML remains canonical and GitHub Markdown remains an alternate public mirror. As of 2026-12-20, updates to these GitHub files are manually published; WordPress-side alternate-link discovery and read-only audits remain separate.
