<p align="center">
  <img src="assets/suno-logo.svg" alt="Suno" width="180" />
</p>

# Suno Ads Library / Libreria annunci Suno

A small library of Suno Meta video ads collected from public ad-library sources, with previews and the scripts used to build the collection.

_Una piccola libreria di annunci video Suno (Meta ads) raccolti da fonti pubbliche di ad library, con anteprime e gli script usati per costruire la raccolta._

> Note: This is a private reference archive. Suno name/logo are Suno property and used here only for identification.
>
> _Nota: questo è un archivio privato di riferimento. Nome/logo Suno sono proprietà di Suno e vengono usati solo per identificazione._

## What's inside / Contenuto

- **26 video ads (MP4)** / **26 annunci video (MP4)**
- **26 thumbnail previews (JPG, one per video)** / **26 anteprime JPG (una per video)**
- **Metadata index** (`index.json`, `index.md`, `manifest.json`) / **Indice metadati** (`index.json`, `index.md`, `manifest.json`)
- **Python scripts** used to discover/download/index the ads (`scripts/`) / **Script Python** usati per trovare/scaricare/indicizzare gli annunci (`scripts/`)

## How it was collected / Come è stata raccolta

1. Scraped the Sprites Suno ads gallery (`https://www.sprites.ai/suno-ads`) to get ad page IDs. / _Estrazione degli ID dalla galleria Sprites Suno (`https://www.sprites.ai/suno-ads`)._
2. For each ad page, extracted the direct MP4 URL (`contentUrl`) when available and downloaded it. / _Per ogni pagina annuncio, estrazione dell’URL MP4 diretto (`contentUrl`) quando disponibile e download._
3. Generated one thumbnail frame per video with `ffmpeg`. / _Generazione di una miniatura per video con `ffmpeg`._
4. Scraped ad-page metadata (title/description/status/links) into an index. / _Estrazione metadati (titolo/descrizione/stato/link) e salvataggio nell’indice._

Source libraries / Librerie sorgente:
- Sprites gallery: https://www.sprites.ai/suno-ads
- Meta Ad Library (Suno page, active / attivi): https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&is_targeted_country=false&media_type=all&search_type=page&view_all_page_id=260207597182199
- Meta Ad Library (Suno page, all / tutti): https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&is_targeted_country=false&media_type=all&search_type=page&view_all_page_id=260207597182199

## Scripts / Script

| Script | Purpose (EN) | Scopo (IT) |
|---|---|---|
| `scripts/extract_suno_ids.py` | Extracts unique Suno ad IDs from the saved Sprites page output. | Estrae gli ID univoci degli annunci Suno dal file salvato della pagina Sprites. |
| `scripts/dl_suno20.py` | Downloads the first 20 ad pages (test batch) and writes a manifest. | Scarica le prime 20 pagine annuncio (batch di test) e scrive un manifest. |
| `scripts/dl_suno_all.py` | Downloads all discovered ad pages, skips already-downloaded files, updates `manifest.json`. | Scarica tutte le pagine annuncio trovate, salta i file già scaricati, aggiorna `manifest.json`. |
| `scripts/suno_index.py` | Fetches per-ad metadata and builds `index.md` / `index.json`. | Recupera i metadati di ogni annuncio e genera `index.md` / `index.json`. |

## Clips / previews / Clip / anteprime

Click a thumbnail to open the MP4 in the repo. / _Clicca una miniatura per aprire il MP4 nella repo._

| Preview / Anteprima | Ad / Annuncio | Size / Dimensione | Links / Link |
|---|---|---:|---|
| [![Suno Video Ad: Made some heat🔥 Comment “Suno” and I’ll send ](thumbs/1024797096784467-Sprites.jpg)](1024797096784467-Sprites.mp4) | **Suno Video Ad: Made some heat🔥 Comment “Suno” and I’ll send you a link to the tool… (Dec 2026)**<br>`1024797096784467` | 5.9 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1024797096784467) · [Meta](https://www.facebook.com/ads/library/?id=1024797096784467) |
| [![Suno Video Ad: French Montana Talks Suno (Dec 2026)](thumbs/1029752072829132-Sprites.jpg)](1029752072829132-Sprites.mp4) | **Suno Video Ad: French Montana Talks Suno (Dec 2026)**<br>`1029752072829132` | 2.77 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1029752072829132) · [Meta](https://www.facebook.com/ads/library/?id=1029752072829132) |
| [![Suno Video Ad: Tired of my messy cables and wanted to try so](thumbs/1056730643888541-Sprites.jpg)](1056730643888541-Sprites.mp4) | **Suno Video Ad: Tired of my messy cables and wanted to try something new with @sunomu… (Dec 2026)**<br>`1056730643888541` | 10.17 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1056730643888541) · [Meta](https://www.facebook.com/ads/library/?id=1056730643888541) |
| [![Suno Video Ad: Make What Moves You (Dec 2026)](thumbs/1127756243391751-Sprites.jpg)](1127756243391751-Sprites.mp4) | **Suno Video Ad: Make What Moves You (Dec 2026)**<br>`1127756243391751` | 4.6 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1127756243391751) · [Meta](https://www.facebook.com/ads/library/?id=1127756243391751) |
| [![Suno Video Ad: I Can&#x27;t Play, But I Can Hum (Dec 2026)](thumbs/1133113716238462-Sprites.jpg)](1133113716238462-Sprites.mp4) | **Suno Video Ad: I Can't Play, But I Can Hum (Dec 2026)**<br>`1133113716238462` | 7.08 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1133113716238462) · [Meta](https://www.facebook.com/ads/library/?id=1133113716238462) |
| [![Suno Video Ad: French Montana x Suno (Dec 2026)](thumbs/1136768682317831-Sprites.jpg)](1136768682317831-Sprites.mp4) | **Suno Video Ad: French Montana x Suno (Dec 2026)**<br>`1136768682317831` | 7.07 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1136768682317831) · [Meta](https://www.facebook.com/ads/library/?id=1136768682317831) |
| [![Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)](thumbs/1140476625549200-Sprites.jpg)](1140476625549200-Sprites.mp4) | **Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)**<br>`1140476625549200` | 5.99 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1140476625549200) · [Meta](https://www.facebook.com/ads/library/?id=1140476625549200) |
| [![Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)](thumbs/1140743305363908-Sprites.jpg)](1140743305363908-Sprites.mp4) | **Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)**<br>`1140743305363908` | 4.43 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1140743305363908) · [Meta](https://www.facebook.com/ads/library/?id=1140743305363908) |
| [![Suno Video Ad: v6.1 and v6.1-wild are here, and they’re more](thumbs/1175603345215366-Sprites.jpg)](1175603345215366-Sprites.mp4) | **Suno Video Ad: v6.1 and v6.1-wild are here, and they’re more in tune with you. (Dec 2026)**<br>`1175603345215366` | 1.79 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1175603345215366) · [Meta](https://www.facebook.com/ads/library/?id=1175603345215366) |
| [![Suno Video Ad: Make Any Song You Can Imagine (Dec 2026)](thumbs/1334064482218385-Sprites.jpg)](1334064482218385-Sprites.mp4) | **Suno Video Ad: Make Any Song You Can Imagine (Dec 2026)**<br>`1334064482218385` | 2.3 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1334064482218385) · [Meta](https://www.facebook.com/ads/library/?id=1334064482218385) |
| [![Suno Video Ad: Unlock your full creative potential with Suno](thumbs/1518420600015658-Sprites.jpg)](1518420600015658-Sprites.mp4) | **Suno Video Ad: Unlock your full creative potential with Suno Studio. (Dec 2026)**<br>`1518420600015658` | 9.01 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1518420600015658) · [Meta](https://www.facebook.com/ads/library/?id=1518420600015658) |
| [![Suno Video Ad: Introducing Suno Visuals 🎥 Turn your songs in](thumbs/1617578479673370-Sprites.jpg)](1617578479673370-Sprites.mp4) | **Suno Video Ad: Introducing Suno Visuals 🎥 Turn your songs into clips, lyric videos… (Dec 2026)**<br>`1617578479673370` | 5.89 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1617578479673370) · [Meta](https://www.facebook.com/ads/library/?id=1617578479673370) |
| [![Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)](thumbs/1645366563288041-Sprites.jpg)](1645366563288041-Sprites.mp4) | **Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)**<br>`1645366563288041` | 5.99 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1645366563288041) · [Meta](https://www.facebook.com/ads/library/?id=1645366563288041) |
| [![Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)](thumbs/1820556085873397-Sprites.jpg)](1820556085873397-Sprites.mp4) | **Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)**<br>`1820556085873397` | 6.83 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1820556085873397) · [Meta](https://www.facebook.com/ads/library/?id=1820556085873397) |
| [![Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)](thumbs/1822547452185604-Sprites.jpg)](1822547452185604-Sprites.mp4) | **Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)**<br>`1822547452185604` | 6.83 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1822547452185604) · [Meta](https://www.facebook.com/ads/library/?id=1822547452185604) |
| [![Suno Video Ad: Studio 2.0 is live. (Dec 2026)](thumbs/1879066026420394-Sprites.jpg)](1879066026420394-Sprites.mp4) | **Suno Video Ad: Studio 2.0 is live. (Dec 2026)**<br>`1879066026420394` | 2.39 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1879066026420394) · [Meta](https://www.facebook.com/ads/library/?id=1879066026420394) |
| [![Suno Video Ad: Studio 2.0 is live. (Dec 2026)](thumbs/1887214145626722-Sprites.jpg)](1887214145626722-Sprites.mp4) | **Suno Video Ad: Studio 2.0 is live. (Dec 2026)**<br>`1887214145626722` | 2.39 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1887214145626722) · [Meta](https://www.facebook.com/ads/library/?id=1887214145626722) |
| [![Suno Video Ad: アイデアをSunoで曲に (Dec 2026)](thumbs/1937502527629708-Sprites.jpg)](1937502527629708-Sprites.mp4) | **Suno Video Ad: アイデアをSunoで曲に (Dec 2026)**<br>`1937502527629708` | 2.67 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1937502527629708) · [Meta](https://www.facebook.com/ads/library/?id=1937502527629708) |
| [![Suno Video Ad: Unlock your full creative potential with Suno](thumbs/1997673184204021-Sprites.jpg)](1997673184204021-Sprites.mp4) | **Suno Video Ad: Unlock your full creative potential with Suno Studio. (Dec 2026)**<br>`1997673184204021` | 9.01 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/1997673184204021) · [Meta](https://www.facebook.com/ads/library/?id=1997673184204021) |
| [![Suno Video Ad: Unlock your full creative potential with Suno](thumbs/2067034980921991-Sprites.jpg)](2067034980921991-Sprites.mp4) | **Suno Video Ad: Unlock your full creative potential with Suno Studio. (Dec 2026)**<br>`2067034980921991` | 9.01 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/2067034980921991) · [Meta](https://www.facebook.com/ads/library/?id=2067034980921991) |
| [![Suno Video Ad: Made some heat🔥 Comment “Suno” and I’ll send ](thumbs/2076175932917481-Sprites.jpg)](2076175932917481-Sprites.mp4) | **Suno Video Ad: Made some heat🔥 Comment “Suno” and I’ll send you a link to the tool… (Dec 2026)**<br>`2076175932917481` | 5.9 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/2076175932917481) · [Meta](https://www.facebook.com/ads/library/?id=2076175932917481) |
| [![Suno Video Ad: Unlock your full creative potential with Suno](thumbs/2192290978226443-Sprites.jpg)](2192290978226443-Sprites.mp4) | **Suno Video Ad: Unlock your full creative potential with Suno Studio. (Dec 2026)**<br>`2192290978226443` | 9.01 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/2192290978226443) · [Meta](https://www.facebook.com/ads/library/?id=2192290978226443) |
| [![Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)](thumbs/2286209238608362-Sprites.jpg)](2286209238608362-Sprites.mp4) | **Suno Video Ad: Marc E. Bassy x Suno (Dec 2026)**<br>`2286209238608362` | 6.65 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/2286209238608362) · [Meta](https://www.facebook.com/ads/library/?id=2286209238608362) |
| [![Suno Video Ad: In Studio 2.0, hit Add Effect on any audio or](thumbs/29214216208245658-Sprites.jpg)](29214216208245658-Sprites.mp4) | **Suno Video Ad: In Studio 2.0, hit Add Effect on any audio or MIDI track and start bu… (Dec 2026)**<br>`29214216208245658` | 3.0 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/29214216208245658) · [Meta](https://www.facebook.com/ads/library/?id=29214216208245658) |
| [![Suno Video Ad: Made some heat🔥 Comment “Suno” and I’ll send ](thumbs/29500406336284183-Sprites.jpg)](29500406336284183-Sprites.mp4) | **Suno Video Ad: Made some heat🔥 Comment “Suno” and I’ll send you a link to the tool… (Dec 2026)**<br>`29500406336284183` | 5.9 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/29500406336284183) · [Meta](https://www.facebook.com/ads/library/?id=29500406336284183) |
| [![Suno Video Ad: Unlock your full creative potential with Suno](thumbs/934847982979404-Sprites.jpg)](934847982979404-Sprites.mp4) | **Suno Video Ad: Unlock your full creative potential with Suno Studio. (Dec 2026)**<br>`934847982979404` | 9.01 MB | [Sprites](https://www.sprites.ai/suno-ads/ad/934847982979404) · [Meta](https://www.facebook.com/ads/library/?id=934847982979404) |

## Notes / Note

- Not all Sprites ad pages expose a direct downloadable MP4; this library contains the ones that did (26 out of 117 pages checked in this run). / _Non tutte le pagine Sprites espongono un MP4 scaricabile direttamente; questa libreria contiene quelli disponibili (26 su 117 pagine controllate in questa esecuzione)._
- Metadata is scraped from ad pages; it may be incomplete or generic for some items. / _I metadati sono estratti dalle pagine annuncio; possono essere incompleti o generici per alcuni elementi._
- Some entries are campaign variants of the same creative. Exact content duplicates (SHA256) exist. / _Alcune voci sono varianti della stessa creatività. Esistono duplicati esatti per contenuto (SHA256)._
