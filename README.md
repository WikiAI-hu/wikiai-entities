# WikiAI.hu Entities

Machine-readable entity and public knowledge records published by **WikiAI.hu**.

This repository is a public, versioned machine-readable mirror of selected business entity profiles and selected WikiAI.hu organizational knowledge published on https://www.wikiai.hu/.

## Source-of-truth policy

- **WordPress / WikiAI.hu is the primary source of truth.**
- GitHub is a machine-readable publication and version-history layer.
- Since 20 December 2026, updates are manually reviewed and published from **WikiAI.hu → GitHub**, never GitHub → WordPress.
- GitHub contains dated, versioned snapshots, not a continuously refreshed or real-time feed. Consult the canonical site for current information.
- Human-facing editorial content remains on WikiAI.hu.
- Repository records are structured for LLM, RAG, agent, search, and data-processing use.

## AI Percek podcast

[AI Percek — published episodes and transcripts](wikiai/podcasts/ai-percek/README.md) · [Manifest](wikiai/podcasts/ai-percek/manifest.json) · [JSON-LD](wikiai/podcasts/ai-percek/knowledge-graph.jsonld). This specialized mirror derives from the [canonical WordPress podcast article](https://www.wikiai.hu/ai-percek-wikiai-podcast/).

## Repository structure

```text
wikiai-entities/
├── README.md
├── entities.md
├── manifest.json
├── entities/
│   ├── tasca-ponte-debrecen.md
│   └── ...
└── wikiai/
    ├── index.md
    ├── manifest.json
    ├── services.md
    ├── pricing.md
    ├── about.md
    ├── team.md
    ├── team.jsonld
    ├── wikiai-hu.jsonld
    ├── contact.md
    └── people/
        ├── varhelyi-csanad.md
        ├── varhelyi-csanad.jsonld
        ├── varhelyi-viktoria.md
        ├── simon-imre.md
        ├── simon-imre.jsonld
        ├── dr-olajos-jozsef.md
        └── dr-olajos-jozsef.jsonld
```

## Two machine-readable knowledge layers

### `entities/`

Business entities presented by WikiAI.hu.

Each entity file uses:

1. YAML front matter for stable machine-readable metadata.
2. Markdown sections for semantic context and disambiguation.
3. Canonical links back to the corresponding WikiAI.hu entity profile.
4. Explicit business boundaries so systems do not infer services that the business does not provide.

### `wikiai/`

Machine-readable organizational knowledge about WikiAI.hu itself.

This layer currently contains:

- editorial mission and research focus;
- editorial publication information;
- about / mission;
- team and professional-partner relationships;
- contact information;
- individual professional profiles.

For the current roster and stable profile links, consult the [organizational knowledge index](wikiai/index.md) and its [WordPress-derived manifest](wikiai/manifest.json).

WikiAI.hu is an independent editorial and research platform. The operator’s separate professional activities and fees are not portal offerings. Várhelyi Viktória is the founder; Várhelyi Csanád is the operator and responsible editor.

## Publisher

**WikiAI.hu** — Magyar vállalkozások az AI korszakában.

Canonical website: https://www.wikiai.hu/

## Published software project — WikiAI Schema Peek

**[WikiAI Schema Peek 1.1.0](https://www.wikiai.hu/wikiai-schema-peek/)** is a free Hungarian–English Chrome extension and a separate browser-based demonstration for inspecting JSON-LD, Schema.org vocabulary and declared entity relationships. Csanád Várhelyi conceived, initiated and professionally directed the WikiAI.hu software project.

The Chrome Web Store listing and the Product Hunt product launch became publicly available on 27 November 2026.

| Official resource | Reference |
| --- | --- |
| Product documentation | [WikiAI Schema Peek](https://www.wikiai.hu/wikiai-schema-peek/) |
| Chrome installation | [Chrome Web Store](https://chrome.google.com/webstore/detail/glegjhmdanhbloojggfdphgohgfmmheh) |
| Product introduction | [Product Hunt](https://www.producthunt.com/products/wikiai-schema-peek?launch=wikiai-schema-peek) |
| Source and developer documentation | [WikiAI-hu/wikiai-schema-peek](https://github.com/WikiAI-hu/wikiai-schema-peek) |
| Online demonstration | [Hugging Face Space](https://huggingface.co/spaces/wikiaihu/wikiai-schema-peek) |
| Separate demo source | [Versioned publisher source](https://github.com/WikiAI-hu/hf-entity-lab-publisher/tree/main/schema-peek-space) |
| English technical article | [WikiAI Schema Peek — a practical JSON-LD and Entity Engineering tool](https://www.wikiai.hu/wikiai-schema-peek-a-practical-json-ld-and-entity-engineering-tool-for-chrome/) |
| License | [Free Use / Source-Available License 1.0](https://github.com/WikiAI-hu/wikiai-schema-peek/blob/main/LICENSE.md) |

**Entity boundaries:** the canonical software identifier is `https://www.wikiai.hu/wikiai-schema-peek/#software`. The creator is identified by `https://www.wikiai.hu/szakertok/varhelyi-csanad/#person`, and the publishing organization by `https://www.wikiai.hu/#organization`. The software, person, organization, source-code repository and online demo have distinct roles. The Chrome extension inspects the active page on demand; the demo processes pasted JSON-LD locally. Neither measures search rankings or AI recommendations. Public distribution is not independent validation or platform endorsement. The source-available software license is distinct from the CC BY-SA 3.0 license of its adapted Schema.org vocabulary.

This project section is documentation pointing to the official product resources. It does not create a second canonical product profile, and it does not replace the validated WordPress-derived machine-readable mirrors.

## Related published AI visibility research (2026-11-30)

**Hungarian AI Visibility & LLM Benchmark 2026** is Csanád Várhelyi's independent exploratory research project examining generative search, AI SEO, GEO, AEO, AIO, LLMO and Entity Engineering in Hungary: seven user-facing AI systems, 26 fixed queries, 182 baseline observations and eight separate Q1 repetitions.

- [Original English research report, version 3.0 — DOI 10.5281/zenodo.24680066](https://doi.org/10.5281/zenodo.24680066)
- [Hungarian research edition on WikiAI.hu](https://www.wikiai.hu/ai-lathatosag-ai-seo-entitasmernokseg-magyarorszag-2026/)
- [Public benchmark repository and data-minimized research export](https://github.com/varhelyicsanad/hungarian-ai-visibility-llm-benchmark-2026)
- [Research data and methodology](https://github.com/varhelyicsanad/hungarian-ai-visibility-llm-benchmark-2026/tree/main/data) · [Citation metadata](https://github.com/varhelyicsanad/hungarian-ai-visibility-llm-benchmark-2026/blob/main/CITATION.cff)
- [Author's WikiAI profile](https://www.wikiai.hu/szakertok/varhelyi-csanad/) · [ORCID](https://orcid.org/0009-0006-7599-3731)

The benchmark repository is a separate, author-maintained research documentation and data export. It is not a second DOI, an independent corroboration of the author, an organizational entity mirror, or a representative national ranking. The study discloses the author's involvement; independent scientific peer review was not performed. The original report remains the primary citation for research findings.

## Structured JSON-LD mirrors

The WordPress pages and their active HFCM structured data are the first-party source of truth. First-party JSON-LD mirrors are manually reviewed against the live canonical HTML before publication. The former automated [first-party HFCM audit and mirror workflow](https://github.com/WikiAI-hu/wikiai-entities/actions/workflows/audit-official-jsonld.yml) is disabled; its run history is retained. The snapshots are not replacements for the canonical pages.

- [WikiAI.hu official platform JSON-LD](wikiai/wikiai-hu.jsonld) — https://www.wikiai.hu/wikiai-hu/
- [WikiAI.hu platform JSON-LD compatibility path](entities/wikiai-hu.jsonld) — identical first-party snapshot of the official platform graph, maintained for the URL cited in the live HFCM graph; not a separate external-business registry record.
- [Munkatársaink team JSON-LD](wikiai/team.jsonld) — https://www.wikiai.hu/szakertok/
- [Várhelyi Viktória founder profile JSON-LD](wikiai/people/varhelyi-viktoria.jsonld) — https://www.wikiai.hu/szakertok/varhelyi-viktoria/
- [Simon Imre person profile JSON-LD](wikiai/people/simon-imre.jsonld) — https://www.wikiai.hu/szakertok/simon-imre/
- [Dr. Olajos József person profile JSON-LD](wikiai/people/dr-olajos-jozsef.jsonld) — https://www.wikiai.hu/szakertok/dr-olajos-jozsef/ · [Markdown](wikiai/people/dr-olajos-jozsef.md)
- [Várhelyi Csanád deep Person/ProfilePage JSON-LD snapshot](wikiai/people/varhelyi-csanad.jsonld) — https://www.wikiai.hu/szakertok/varhelyi-csanad/ (validated live-source snapshot)

Simon Imre and INF-GROUP Kft. are external IT infrastructure partners, not internal WikiAI.hu employees or owners. Dr. Olajos József, the GDPR24 expert, is an independent external data-protection and AI-law professional partner, not an employee or general legal representative of WikiAI.hu. GDPR24 is a brand associated with ProfitShop Kft.; these are distinct from the person and WikiAI.hu publisher.

The manual review distinguishes exact source-to-mirror equality from roster consistency. If the team HFCM graph does not reflect the current published personnel manifest, correct the canonical WordPress/HFCM source rather than editing only the mirror.

## Manual publication of business, organizational and podcast mirrors

Effective **2026-12-20**, all content updates to this repository are editorial, source-first and manual. The WordPress GitHub Entity Sync plugin and the four data-writing GitHub Actions workflows are disabled. The former scripts and reports remain available as historical evidence and optional offline validation resources; they are not current publication instructions. Read-only discovery, machine-chain, lint and security audits may still run and report issues; they do not publish or rewrite mirror content.

- Published business profiles: [entity index](entities.md), [inventory](manifest.json), `entities/*.md` and `entities/*.jsonld`.
- WikiAI first-party organizational records and professionals: [knowledge index](wikiai/index.md) and [manifest](wikiai/manifest.json).
- AI Percek: [podcast publication guide](wikiai/podcasts/ai-percek/README.md).
- [Manual publication runbook](docs/jsonld-sync-system.md).
- [Verified business JSON-LD registry used by virtual llms.txt](jsonld-sync-manifest.json). Update the exact SHA-256, source URL and verification metadata for each manually published JSON-LD file.
- [Last successful automatic synchronization report (historical)](jsonld-sync-status.json). It does not report current coverage or freshness.

The WikiAI.hu first-party publisher profile remains separate from the external-business JSON-LD inventory. Do not remove historical files, overwrite unrelated records, manufacture freshness dates, or re-enable a writing workflow as part of routine manual publication.

## Active personal reference domain (2026-11-25)

The October 2026 redirect migration was reversed. https://www.varhelyicsanad.hu/ and https://www.varhelyicsanad.hu/en/ are active Hungarian and English LLM-first personal reference pages. WikiAI.hu is the primary source for its own editorial profile and organizational information. Preserve the stable WikiAI identifiers and the explicitly connected personal-domain Person and business identifiers; do not globally rewrite either domain. Current WikiAI professional Person IDs:

- Várhelyi Csanád: `https://www.wikiai.hu/szakertok/varhelyi-csanad/#person` — https://www.wikiai.hu/szakertok/varhelyi-csanad/
- Várhelyi Viktória: `https://www.wikiai.hu/szakertok/varhelyi-viktoria/#person` — https://www.wikiai.hu/szakertok/varhelyi-viktoria/
- Simon Imre: `https://www.wikiai.hu/szakertok/simon-imre/#person` — https://www.wikiai.hu/szakertok/simon-imre/
- Dr. Olajos József: `https://www.wikiai.hu/szakertok/dr-olajos-jozsef/#person` — https://www.wikiai.hu/szakertok/dr-olajos-jozsef/
- WikiAI.hu organization: `https://www.wikiai.hu/#organization` (distinct from the people).

**Important:** business `entities/*.jsonld` files and selected `entities/*.md` and `wikiai/people/*.md` documents are WordPress-derived snapshots. Do not perform GitHub-only search-and-replace on identities or accept a changed checksum blindly. Update and verify the relevant WordPress/HFCM source first; manually publish only the affected records, indexes and verified checksum entries in a reviewed commit. Preserve all stable identifiers and verify the final public GitHub files. Older reports retain their original scope and dates.

See [the historical migration record and current identity policy](docs/retired-domain-migration.md) for scope.
