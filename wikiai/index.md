---
document_type: "knowledge_hub"
entity_name: "WikiAI.hu"
language: "hu-HU"
status: "published"
canonical_url: "https://www.wikiai.hu/"
source_of_truth: "wordpress"
sync_direction: "wordpress-to-github"
publication_mode: "manual"
publication_policy_effective: "2026-12-20"
synced_at: "2026-12-26T15:07:54Z"
---

# WikiAI.hu – public knowledge mirror

Ez a könyvtár a WikiAI.hu saját szervezeti, szerkesztőségi, szakmai, szakértői és kapcsolati információinak nyilvános, verziózott, géppel olvasható Markdown-tükre.

A WikiAI.hu WordPress-webhelye az elsődleges forrás. A GitHub másodlagos, verziókövetett publikációs tükör. 2026. december 20-tól a frissítések kézzel, forrásellenőrzéssel történnek; az egyes fájlok dátumai a legutóbbi tényleges forrásverziót jelölik.

## Fő dokumentumok

- [Szakmai küldetés](services.md)
- [Megjelenés](pricing.md)
- [Rólunk](about.md)
- [Munkatársaink és szakmai partnereink](team.md)
- [Kapcsolat](contact.md)

## Szemelyek

- [Várhelyi Csanád](people/varhelyi-csanad.md)
- [Várhelyi Viktória](people/varhelyi-viktoria.md)
- [Simon Imre](people/simon-imre.md)
- [Dr. Olajos József](people/dr-olajos-jozsef.md)

## Gepi index

- [WikiAI manifest](manifest.json)
- [Szervezeti JSON-LD-tükör](wikiai-hu.jsonld)
- [Azonos szervezeti gráf – kompatibilitási útvonal](../entities/wikiai-hu.jsonld) (első kézből származó portálgráf, nem külön külső vállalkozási rekord)
- [Munkatársaink JSON-LD-tükre](team.jsonld)
- [Korábbi Markdown-szinkronizálás állapota (történeti)](knowledge-sync-status.json)

## Személyes JSON-LD-tükrök

- [Várhelyi Viktória – alapítói JSON-LD](people/varhelyi-viktoria.jsonld)
- [Simon Imre – személyes JSON-LD](people/simon-imre.jsonld)
- [Dr. Olajos József – személyes JSON-LD](people/dr-olajos-jozsef.jsonld)

[Várhelyi Csanád – teljes személyes JSON-LD gráf](people/varhelyi-csanad.jsonld) · az élő [WikiAI.hu szakmai profil](https://www.wikiai.hu/szakertok/varhelyi-csanad/) ellenőrzött HFCM JSON-LD tükre. A JSON-LD és a Markdown külön fájlokban, kézi, ellenőrzött WordPress-forrású publikációval frissül; nincs folyamatos automatikus szinkron. A saját [magyar](https://www.varhelyicsanad.hu/) és [angol](https://www.varhelyicsanad.hu/en/) referenciaoldal önálló LLM-first szakmai információforrás.

## AI Percek podcast

- [Epizódok és átiratok](podcasts/ai-percek/README.md)
- [Manifest](podcasts/ai-percek/manifest.json) · [JSON-LD](podcasts/ai-percek/knowledge-graph.jsonld)
- [Elsődleges WordPress-forrás](https://www.wikiai.hu/ai-percek-wikiai-podcast/)

## Entitáshatár

A `wikiai/` könyvtár a WikiAI.hu saját szervezetét és szerkesztőségi küldetését mutatja be. A portálon szereplő külső vállalkozások külön, az `entities/` könyvtárban találhatók.
