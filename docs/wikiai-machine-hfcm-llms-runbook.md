# WikiAI.hu HFCM -> Machine HTML -> GitHub -> virtual llms.txt

Deployment: 2026-10-17. WordPress/Code Snippets remain canonical. GitHub is a secondary, version-controlled mirror. No physical `/llms.txt` file is required.

**2026-12-20 publication policy:** GitHub content-writing automation is disabled in favor of [manual source-first publication](jsonld-sync-system.md). WordPress-side machine generation, HEAD discovery and virtual llms.txt are separate; keep the verified JSON-LD registry current with manual publications.

## Production components

| Component | Active code | Job |
| --- | --- | --- |
| Virtual short llms.txt | Code Snippets #102 | GET /llms.txt, dynamic entity/knowledge/verified JSON-LD links |
| Virtual long llms-full.txt | Code Snippets #103 | Long-context snapshot, independent fetch of wikiai/manifest.json |
| Entity HTML Generator | Code Snippets #107 | HFCM source -> /entity/SLUG.html |
| Rendered fallback | Code Snippets #115 | Rendered WordPress JSON-LD -> /entity/SLUG.html when primary fails |
| HFCM save-event watcher | Code Snippets #117 | Immediate regeneration on supported HFCM admin save/toggle |
| Internal HFCM GET-only adapter | Code Snippets #129 | Authenticated HFCM metadata and UTF-8-dechunked, decoded source |
| Scheduled source watchdog | Code Snippets #132 | Every ~15 min: fingerprint HFCM+post edits, refresh changed machines |
| Entity discovery and status | Code Snippets #111 | Index and live virtual llms.txt status |
| WikiAI Machine Delivery | Plugin v0.2.2 | Published first-party JSON/HTML machine catalog |
| GitHub entity Markdown | Manual publication (sync plugin inactive) | Business Markdown records and root manifest.json |
| GitHub deep JSON-LD | Manual publication (writing workflow disabled) | Source-verified HFCM snapshots and checksum registry |
| GitHub knowledge | Manual publication (writing workflows disabled) | Published organizational pages, expert Markdown and first-party JSON-LD |

The deprecated #57 (temporary writable HFCM bridge), #61 (temporary HFCM audit helper), and #130 (temporary admin-only code inspector) must remain **inactive**. #112 (old llms.txt post-processor) is now **inactive** because #102 writes the entity link itself.

## Internal HFCM adapter

Source: [wordpress/snippets/wikiai-hfcm-readonly-adapter.php](../wordpress/snippets/wikiai-hfcm-readonly-adapter.php)

Endpoints:
- GET `/wp-json/wikiai-hfcm/v1/list`
- GET `/wp-json/wikiai-hfcm/v1/snippet-chunk/{id}?offset=0&length=2200`

They are read-only. The source is accessible only to authorized administrators or in genuine **internal WP-Cron** execution. They must return HTTP 401/403 to anonymous web requests. The adapter HTML-decodes entire HFCM source **before** splitting into chunks; previous source was stored as `&lt;script` and `&quot;`, preventing direct use by #107.

## HFCM source watchdog

Source: [wordpress/snippets/wikiai-hfcm-consistency-watchdog.php](../wordpress/snippets/wikiai-hfcm-consistency-watchdog.php)

WordPress cron event: `wikiai_hfcm_watchdog_tick`, custom recurrence `wikiai_hfcm_15min` (900 seconds). WP-Cron runs when traffic or server cron triggers it; do not promise precise 15-minute execution.

- Audits published business profiles in category #8, except first-party profile #637.
- Fingerprints active, post-specific HFCM script ID and hash plus WordPress modification timestamp.
- Non-destructive **first-run baseline**; no blanket overwrite.
- On later source changes, regenerates only affected `/entity/SLUG.html` records and evicts the WordPress post cache where supported.
- If the active HFCM source is absent or generated machine HTML shrinks unexpectedly, records an error and retains the previous good HTML where possible. Does not rewrite HFCM or business WordPress content.
- Regenerates WordPress-side machine HTML only; does not publish to GitHub.

Admin-only endpoints:
- GET `/wp-json/wikiai-hfcm-watchdog/v1/status`
- POST `/wp-json/wikiai-hfcm-watchdog/v1/reconcile` for a baseline/current-state check
- POST `/wp-json/wikiai-hfcm-watchdog/v1/reconcile` with `{"post_id": 1517, "force": true}` for a controlled, guarded regeneration of a single business

Be careful with forced regeneration; no bulk destructive tool is exposed. The current/last change report is stored in WordPress option `wikiai_hfcm_watchdog_status_v1`; managed source fingerprints in `wikiai_hfcm_watchdog_hashes_v1`.

## Virtual llms.txt

Source: [wordpress/snippets/wikiai-virtual-llms-txt.php](../wordpress/snippets/wikiai-virtual-llms-txt.php)

The original Code Snippets #102 is backed up **inactive** as #131, for rollback. Do **not** enable both at the same time because they declare the same PHP functions.

The virtual document reads:
- GitHub root `manifest.json` (existing last-good cache, canonical entity inventory).
- GitHub `wikiai/manifest.json` (dynamic WordPress expert profiles, no fixed retired-person list).
- GitHub `jsonld-sync-manifest.json` (SHA-256-registered JSON-LD mirrors, not a handwritten slug array). Despite its historical name, update the registry manually with the exact source-verified file checksum and canonical URL whenever a business JSON-LD is added or changed. The previous automated status report is historical.
- Explicit `https://www.wikiai.hu/entity/` machine HTML directory.

The new external manifests use 10-minute transients and last-known-good caches to remain available during a GitHub RAW outage. WordPress's published pages are canonical; GitHub is not a replacement.

**Code Snippets #111** previously reported `llms_has_entity_index:false` whenever no physical `/llms.txt` file existed. Its diagnostic now inspects the actual virtual document from #102, yielding `llms_source:virtual-code-snippets` and `llms_has_entity_index:true`. Its pre-migration version is retained inactive as #133.

The old `wikiai_ed2_last_sync` date and `llms:false` are historical records of a previous physical file patch attempt, not current virtual-document health. Do not erase past diagnostics to fake recent execution.

## Verified results during rollout

- Admin-only HFCM source can be fetched and decoded, while anonymous access is blocked.
- Porvadászok entity #1517 regenerated directly from active HFCM #40 (over 160 KB).
- All **17 of 17 external businesses** now have machine HTML and an associated nonzero HFCM script ID.
- Source watchdog baselined 17 businesses and successfully force-regenerated Porvadászok, Európa Terv, Vargánya and other historical HFCM-derived records without source loss.
- WordPress Machine Delivery remains `ready` with 103 consistent records, without missing machine JSON/HTML files.
- The live virtual llms.txt contains exactly one entity directory link, all 17 company JSON-LD mirrors, the current three professional people, and no old Molnár András profile.
- Repository PHP snippets passed syntax validation in GitHub Actions.

## Continuous verification

The live audit checks both virtual TXT endpoints. The short index must link to the long context and every current document/person in the published knowledge manifest. The long context must return plain text, include its end marker, and contain exactly one complete, correctly paired source block for each published entity Markdown record, external business JSON-LD record, organizational document and person plus the repository indexes and structured manifests. Structured blocks must contain valid JSON; a missing, duplicated or truncated block fails the audit. The long-context response is bounded at 16 MB for audit safety. Neither endpoint audit rewrites the live data.

The former first-party HFCM writing audit retried a parseable HTML response that temporarily omitted the expected graph up to twice (3 and 6 seconds). It is disabled. For manual review, persistent omissions, malformed/conflicting graphs, failed identity checks and source/mirror differences block publication; retain the last verified mirror.

- [Daily machine/llms security and discovery audit](https://github.com/WikiAI-hu/wikiai-entities/actions/workflows/audit-wikiai-machine-chain.yml)
- [PHP syntax lint](https://github.com/WikiAI-hu/wikiai-entities/actions/workflows/lint-wikiai-php.yml)
- [Historical automatic JSON-LD mirror health](https://github.com/WikiAI-hu/wikiai-entities/blob/main/jsonld-sync-status.json)
- [Verified business mirror registry (manual updates)](https://github.com/WikiAI-hu/wikiai-entities/blob/main/jsonld-sync-manifest.json)
- [Current knowledge mirror](https://github.com/WikiAI-hu/wikiai-entities/blob/main/wikiai/manifest.json)

## Remaining separate tasks

The earlier eight nonblocking quality warnings in three companies (Hajdúszoboszlói Ásványvíz, Porvadászok and Vargánya Étterem) were historical findings. The repository report checked on 2026-12-03 contains 17 successful business mirrors, zero errors and zero warnings. The [last successful automatic synchronization report](../jsonld-sync-status.json) is historical, not a current freshness check. Never clear warnings merely to make an audit green.

The new Dr. Olajos József profile is present in the personnel Markdown manifest and its own verified HFCM mirror. At the 2026-12-03 review, the team HFCM snapshot still listed only Simon Imre as an external partner and used older personal-domain identifiers for the two internal persons. This is a source-level discrepancy, not a failed GitHub copy. Review the canonical team HFCM source before regenerating its mirror. The roster parity report surfaces this independently of source-to-mirror synchronization. Distinguish crawl/indexing outcomes in Google Search Console from machine mirror health.


## 2026-12-16 — source diagnostics and discovery

The podcast mirror is discoverable in the root and organizational indexes. The virtual short llms.txt source snippet includes the canonical podcast and mirror links; deployment and cache verification must happen on WordPress. The full-document renderer remains a separate production snippet; do not copy all transcripts into it just for discovery.

WordPress REST and HTML audits remain fail-closed. HTTP 403 (authorization/WAF denial) is not retried as a transient transport failure, and no WAF bypass or crawler impersonation is used. Record timestamp, request path, status, response content type and origin/CDN log event; a server administrator must diagnose recurring 403s or 200 responses with absent head graphs. Preserve the last verified mirror on failed reads.

The first-party team audit reports missing published expert records and unresolved legacy identifiers. Fix those in the verified live HFCM source, not generated mirrors. The active personal-domain Person ID is not a retired domain; the specific historical Viktória founder URL is a legacy alias.


### Full-context payload parity (2026-12-16)

The live machine-chain audit now compares every required embedded payload with
the source file in the exact workflow checkout. Markdown is normalized only for
line endings and outer whitespace; JSON and JSON-LD are parsed without duplicate
keys or nonstandard constants, then serialized with sorted object keys.
SHA-256 fingerprints detect valid-but-stale payloads. A mismatch is an explicit
snapshot-parity failure and can mean WordPress or GitHub cache lag or a concurrent
main update; it does not by itself prove data corruption. Recheck once the source
and aggregate cache converge. Do not edit the generated mirrors to make the check pass.

### Profile roster coverage and active editor identity

The team directory can reference the active Várhelyi Csanád Entity Home
(`https://www.varhelyicsanad.hu/#person`) when the verified name, editor role,
personal URL and WikiAI profile match. This narrow exception avoids treating the
valid active domain as a retired identifier. It is not a general exemption.
On 2026-12-16 the legacy Viktória HTML URL returned a 404 page in a normal
browser, and the live team graph exposed three Person nodes while its visible
directory linked to four published profiles. Viktória's own profile still used the
legacy identifier. The roster audit additionally reports any published profile
with no managed JSON-LD mirror. The source must be corrected and validated before
enrolling the missing mirror; do not generate or edit an inferred graph.
