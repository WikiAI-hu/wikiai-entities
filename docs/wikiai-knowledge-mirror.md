# WikiAI.hu - dynamic organizational knowledge mirror

**Source of truth:** published WordPress pages at https://www.wikiai.hu/.
**GitHub:** secondary public Markdown and knowledge indexes.

## Why this exists

The older WordPress plugin **WikiAI GitHub Knowledge Sync 0.1.3** had an obsolete fixed staff mapping: former WordPress page #145 remained in its admin list and generated knowledge manifest after the page no longer existed. It did not dynamically add the published Simon Imre profile (#1334) to its person list.

The replacement GitHub Actions job reads the public WordPress REST list of **published pages** and derives its roster from actual published /szakertok/SLUG/ person pages. Person IDs are not hardcoded as a permanent allow-list. New profiles appear when published; unpublished or deleted profiles disappear from index and manifest. It never invents nonpublic people.

## Mirrored content

Core organizational Markdown (5 published pages):

- wikiai/services.md - WordPress #101
- wikiai/pricing.md - WordPress #202
- wikiai/about.md - WordPress #21
- wikiai/team.md - WordPress #22
- wikiai/contact.md - WordPress #23

Dynamic people:

- wikiai/people/SLUG.md for each published expert profile at /szakertok/SLUG/
- wikiai/manifest.json - dynamically derived published pages/person list
- wikiai/index.md - dynamically derived staff/partner links
- wikiai/knowledge-sync-state.json - tracked SHA-256 checksums
- wikiai/knowledge-sync-status.json - audit and orphan report

Existing Markdown stays byte-for-byte if its WordPress modified timestamp is unchanged. Updated pages are converted from current rendered WordPress HTML, using a pinned HTML-to-Markdown library. Git history retains older versions. Out-of-band changes to an enrolled managed mirror force a fresh, validated WordPress read and regeneration. If the source cannot be validated, the existing mirror is not overwritten or re-enrolled.

## Scheduling

- Every hour at approximately minute 15 (GitHub Actions timing may be delayed).
- On pushes to main affecting the script, workflow, knowledge manifest/index, or person Markdown.
- Manually via Actions -> Mirror WikiAI organizational knowledge from WordPress -> Run workflow.

No WordPress-to-GitHub write token is stored in this job. GitHub Actions uses the scoped repository token.

## Separation and safety

- **Do not deactivate WikiAI GitHub Entity Sync**: it publishes the separate business Markdown records in entities/ and maintains the root business manifest used by JSON-LD automation.
- **WikiAI GitHub Knowledge Sync is a different plugin.** Its WordPress-side HTML/Markdown link discovery and root-manifest repair are not recreated by the GitHub-only job. Evaluate these features before deactivation.
- The new job never modifies the business entities/ folder.
- It does **not** overwrite wikiai/team.jsonld, wikiai/wikiai-hu.jsonld, or wikiai/people/*.jsonld. The separate first-party HFCM audit and mirror workflow manages its enrolled JSON-LD files.
- Missing core WordPress pages and incomplete REST inventories cause an error rather than incomplete publication.
- Unpublished/deleted people are removed from index/manifest; orphan Markdown is flagged instead of being deleted silently.

## Verified migration (2026-10-17)

The 5 core pages and all 3 then-published expert profiles were confirmed. Knowledge manifest/index include Várhelyi Csanád, Várhelyi Viktória and Simon Imre. The former page #145 is absent from the published WordPress inventory and from the current knowledge manifest/index.

The legacy plugin was **not** deactivated by the repository migration; this runbook does not claim replacement of WordPress-side HTML discovery.

## Pre-publication validation

The shared `.github/scripts/validate-wikiai-knowledge.py` guard verifies all five core page mappings, unique WordPress IDs and Markdown paths, canonical URL and source ID parity, expert-role and index consistency, and the published phone priority. It runs after the first sync and after each retry from a new main-branch head; failed checks prevent a push. Unknown profile roles default to `professional_profile` unless the published source explicitly documents a partnership. This does not change the existing verified staff or partner identities.

## Current expert mirror enrollment (2026-12-03)

Dr. Olajos József (#2388) is now included in the published personnel inventory, with an external-professional-partner role derived from the WordPress profile. The canonical profile, Markdown mirror and validated first-party HFCM JSON-LD mirror are distinct representations of the same published profile:

- https://www.wikiai.hu/szakertok/dr-olajos-jozsef/
- [Markdown](../wikiai/people/dr-olajos-jozsef.md)
- [JSON-LD](../wikiai/people/dr-olajos-jozsef.jsonld)

The current knowledge synchronization includes five core pages and four published people. Internal profiles precede external profiles; stable WordPress page-ID order follows for the remaining profiles. Non-published profiles are excluded even if an unexpected REST response contains them.

**Source parity:** a successful mirror run proves the graph was copied from the validated public HFCM source. It does not prove that the team HFCM source includes every current professional partner. The first-party audit reports roster coverage separately; missing persons, role differences or legacy identifiers require review of the canonical team graph. A warning must never be repaired by rewriting the generated mirror alone.

## Monitoring

- [Actions](https://github.com/WikiAI-hu/wikiai-entities/actions/workflows/sync-wikiai-knowledge.yml)
- [Knowledge audit](https://github.com/WikiAI-hu/wikiai-entities/blob/main/wikiai/knowledge-sync-status.json)
- [Knowledge manifest](https://github.com/WikiAI-hu/wikiai-entities/blob/main/wikiai/manifest.json)
- [Knowledge index](https://github.com/WikiAI-hu/wikiai-entities/blob/main/wikiai/index.md)

Canonical search-engine URLs remain the live WordPress pages, not GitHub Markdown links.


## HTML HEAD Markdown discovery (2026-10-17)

After uninstalling the old Knowledge Sync WordPress plugin, the corresponding site-side link discovery was moved to **Code Snippets #128: WikiAI - Global GitHub Markdown Head Discovery**, version 1.1.0. Its authoritative PHP source is versioned at [wordpress/snippets/wikiai-markdown-head-discovery.php](../wordpress/snippets/wikiai-markdown-head-discovery.php).

- Published organizational pages #101, #202, #21, #22 and #23: GitHub mirror alternate links to their fixed Markdown files.
- All published expert profiles under /szakertok/SLUG/: dynamically generated GitHub mirror alternate links to wikiai/people/SLUG.md.
- Published companies in category #8: the existing WordPress WikiAI entity discovery layer retains its own correct GitHub mirror links. #128 **does not** duplicate those links. WikiAI first-party profile #637 is the exception covered by #128.
- Code Snippets #123 (older manual team + Simon Imre Markdown link) was deactivated to prevent duplication and remains available for rollback.
- Code Snippets #17 (own-domain Markdown eligibility) remains active, as does the LLM Markdown plugin. The own-domain per-company .md link is a separate representation; this document does not assert that every organizational page has an own-domain per-page .md endpoint.
- WP Super Cache was cleared after code changes.

**Verification:** GitHub Actions [Audit live WikiAI HTML Markdown links](https://github.com/WikiAI-hu/wikiai-entities/actions/workflows/audit-markdown-discovery.yml) downloaded live public HTML and checked each linked GitHub Markdown alternate in the HEAD. The first clean audit passed **26 of 26 published pages** with exactly one matching per-page GitHub Markdown link; no duplicate same-destination alternates. A scheduled daily audit helps detect future regressions.

WordPress HTML remains canonical, GitHub Markdown remains an alternate public mirror, and the GitHub-side file synchronization is controlled by the independent Knowledge Mirror and Entity Mirror workflows.
