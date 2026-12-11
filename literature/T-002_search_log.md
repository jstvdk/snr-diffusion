# T-002 search log

*Claude, 2026-12-01. All queries used generic physics terms. WebSearch returns an answer summary with links, not raw hit lists, so "returned" is what the summary reported. Anything quoted in the main file as verified was opened as a PDF, unless marked abstract.*

## A. Web searches (WebSearch tool)

| # | Mode | Query | Returned (useful hits) |
|---|---|---|---|
| 1 | extended | supernova remnant escaping cosmic rays spatially dependent diffusion coefficient two-zone gamma-ray spectrum molecular cloud | Telezhinsky+2012 (1112.3194); Zhang & Chen 2016 (1510.01893); Chen+2026 (2608.18954); S147 (2601.20210); G21.8−3.0 (2611.23744) |
| 2 | standard | Li Liu Giacinti gamma-ray break supernova remnant diffusion length sqrt(4 D t) spectral steepening 3delta/2 | did not find Li+; returned Celli+2019, Li & Chen 2012, Ohira+2011, Malkov+ (1206.1384) |
| 3 | extended | energy-dependent morphology escaped cosmic rays halo around middle-aged supernova remnant GeV TeV size diffusion | Celli+2019; Brose+2021 (2108.10773); Jouvin+2020 (2011.00214); Chen+2026 |
| 4 | standard | W28 north south molecular clouds different distances diffusion coefficient energy dependence escaping protons shell source | Gabici+2010 (1009.5291); Fujita-type W28 papers; Casanova W28 (1403.6878); Nava & Gabici (1304.1172) |
| 5 | standard | time-dependent diffusion coefficient suppressed halo around supernova remnant turbulence damping escaped cosmic rays gamma rays | Telezhinsky+2012; Celli+2019; Nava+2019 (1903.03193) |
| 6 | extended | arXiv 2025 supernova remnant escaped cosmic rays slow diffusion zone halo gamma-ray spectral steepening above break measure diffusion index | W44 MAGIC (2501.03889); G335.2+0.1 (2507.08709); γ Cygni (2411.06730); Bao+2024 (2405.08385) |
| 7 | standard | CRIPTIC cosmic ray propagation code public Bitbucket spatially varying diffusion supernova remnant | CRIPTIC docs (criptic.readthedocs.io), Krumholz+2022; Bitbucket not confirmed |
| 8 | standard | W44 molecular cloud illuminated escaped cosmic rays diffusion coefficient energy-dependent gamma-ray morphology Fermi LHAASO | MAGIC+Fermi W44; LHAASO W44 ICRC 2025 abstract (indico) |
| 9 | standard | RATPaC code public release Telezhinsky Brose Pohl github | nothing relevant (unrelated "RAT" codes); public release not found |
| 10 | standard | GALPROP DRAGON2 position-dependent diffusion coefficient supernova remnant source term time-dependent escape | DRAGON2 (1607.07886), GALPROP v57 (2112.12745), Stall & Mertsch (2509.14776) |
| 11 | extended | W28 gamma-ray morphology energy dependent GeV TeV clouds north south escaped cosmic rays diffusion model fit Fermi H.E.S.S. 2023 2024 2025 | PoS ICRC2023 923 (Einecke+); Chen+2026; Casanova W28 (A&A 2020) |
| 12 | standard | second spectral break TeV IC 443 gamma-ray spectrum steepening above GeV break escape dilution diffusion LHAASO MAGIC | LHAASO IC 443 (2510.26112); H.E.S.S. IC 443 (2510.02843); HAWC IC 443 (2501.12613) |
| 13 | extended | halo of escaped cosmic rays around supernova remnant slow diffusion zone radius gamma-ray emission Fermi-LAT stacking extended emission around SNRs | no stacking study found; Fujita+2010 (1002.4871); HB9 PoS ICRC2023 830; Jacobs+ (2112.09708) |
| 14 | standard | Nava Gabici Marcowith self-generated turbulence escaping cosmic rays supernova remnant gamma-ray molecular cloud diffusion suppression time dependent | Nava+2016 (1606.06902), 2019 (1903.03193), Brahimi+ (1909.04530), Malkov+2013 (1207.4728), Bao+2024 |
| 15 | standard | Vink supernova remnant cosmic ray escape diffusion coefficient gamma-ray break age middle-aged remnants 2026 | no Vink paper on this topic; Kosenko, Blinnikov & Vink 2011 (snippet only, unverified) |

Not run: ADS, Semantic Scholar, Google Scholar, TeVPA / Gamma-2024 / Gamma-2026 proceedings searches, ICRC-2025 searches by name (only the W44-LHAASO abstract surfaced).

## B. INSPIRE-HEP forward citations (2026-12-01)

Script `literature/T-002_citations/inspire_fetch.py`: finds the record by `arxiv:<id>`, then `refersto:recid:<recid>`, paging 100 at a time. An earlier version used `refersto:arxiv:<id>` directly, which INSPIRE treated as a free-text query (returned unrelated records, run killed). Results in `literature/T-002_citations/cit_<id>.tsv`.

| Paper | recid | Citing records returned |
|---|---|---|
| Celli+2019 (1906.09454) | 1741071 | 85 |
| Brose+2020 (1909.08484) | 1754735 | 56 |
| Ohira+2011 (1007.4869) | 863373 | 195 |
| Gabici+2009 (0901.4549) | 812146 | 304 |
| Li, Liu & Giacinti 2024 (2408.09141) | 2819231 | **0** (not yet indexed) |
| Brose+2021 (2108.10773) | 1909935 | 35 |
| Telezhinsky+2012 (1112.3194) | 1081348 | 41 |
| Tang 2019 (1707.00958) | 1608585 | 18 |
| Li & Chen 2012 (1108.4541) | 924791 | 65 |
| Bao+2024 (2405.08385) | 2785590 | 4 |

I scanned all titles from 2019 on for escape, diffusion, halo, zone, morphology, illumination, dilution, break and steepening, and listed the 2024–2026 ones in full for Celli+2019, Brose+2020, Brose+2021, Telezhinsky+2012, Tang 2019, Li & Chen 2012 and Bao+2024 (Ohira+2011: 2023+; Gabici+2009: 2025+ only). Abstracts were checked only for the ones carried into the main table. Titles seen but **not** read: 2604.22621, 2607.13991, 2603.28701 (abstract read), 2012.12073, 2108.11688, 2608.08449, "Searching for escaped cosmic rays from SNRs using Fermi-LAT data" (2025, no arXiv ID), 2412.20836, W51 Fermi morphology (2025, no ID).

## C. arXiv API and page fetches

- arXiv API (`export.arxiv.org/api/query?id_list=`) for abstracts: 2405.08385, 2507.08709, 2501.03889, 2509.14776, 2111.03774, 2411.06730, 2509.08447, 2601.20210, 2611.23744; 2609.35093, 2611.24300, 2611.14107, 2602.07610, 2604.18703, 2608.18481, 2607.29488, 2611.21317; 2410.01472, 2112.12745, 2011.00214, 1606.06902, 1207.4728, 1901.10477, 2603.28701; 2010.15854, 2507.17622, 2503.14651, 2112.09708, 2507.11208, 2410.13484, 2606.19701, 2310.19616.
- PDFs downloaded to `data/raw/T-002_papers/` (30 files, DS-013) and converted with `pdftotext`: 1002.4871, 1007.4869, 1009.5291, 1108.4541, 1112.3194, 1510.01893, 1606.06902, 1707.00958, 1909.04530, 1909.08484, 2010.15854, 2108.10773, 2112.09708, 2405.08385, 2408.09141, 2411.06730, 2501.03889, 2507.08709, 2509.08447, 2510.01340, 2510.02843, 2510.26112, 2602.07610, 2604.18703, 2607.29488, 2608.18481, 2608.18954, 2609.35093, 2611.23744, 2611.24300.
  - Read in substance (full-text sections, see status in the main file): 1007.4869, 1108.4541, 1112.3194, 1510.01893 (start), 1707.00958, 1909.08484, 2108.10773, 2405.08385, 2408.09141, 2510.01340, 2510.26112, 2609.35093, 2604.18703, 2501.03889 (§4), 1009.5291, 2608.18954 (earlier, chen2026.md).
  - Downloaded but only abstract/greps used: 1002.4871, 1606.06902, 1909.04530, 2010.15854, 2112.09708, 2411.06730, 2507.08709, 2509.08447, 2510.02843, 2602.07610, 2607.29488, 2608.18481, 2611.23744, 2611.24300.
- PoS pages (metadata and abstract only): pos.sissa.it/444/923 (Einecke+, W28 morphology); pos.sissa.it/444/830 (Oka & Ishizaki, HB9).
- CRIPTIC docs: criptic.readthedocs.io (main page, `getting.html`, `propagation.html`). The licence page and the hosting location were not read.
- Failed or not done: no full text of Aharonian & Atoyan 1996, Gabici+2009, Fujita+2009/2010, Ohira+2010, Li & Chen 2010.
