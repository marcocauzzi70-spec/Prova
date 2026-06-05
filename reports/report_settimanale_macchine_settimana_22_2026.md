# Report settimanale controlli in produzione - Settimana 22/2026
Fonte dati: esportazione Qlik/MES `rPPFSjH (1).xlsx`, foglio `MyWorkSheet-1`.
Periodo rilevato nel file: **2026-05-25 - 2026-05-29**. La settimana ISO 22/2026 va da lunedì 2026-05-25 a domenica 2026-05-31.

## Sintesi generale
- Righe di misurazione analizzate: **493**.
- Controlli distinti: **83**.
- Controlli con esito non conforme: **56** (**67.5%** dei controlli).
- Misurazioni non conformi: **160**.
- Macchine presenti: **9**.

## Attenzioni sulla coerenza degli esiti
Sono presenti controlli con `Esito controllo = Conforme` ma con una o più righe di `Esito misurazione = Non conforme`; questi casi sono riportati come conformi nel conteggio dei controlli, ma le relative misurazioni NC restano evidenziate.

| ID Controllo | Macchina | Articolo | Misurazioni NC | Righe totali controllo |
|---:|---|---|---:|---:|
| 48912 | 406 - RUB/CP SAN | 7046242N | 2 | 23 |
| 48970 | 406 - RUB/CP SAN | 7046242N | 2 | 22 |
| 48987 | 406 - RUB/CP SAN | 7046242N | 1 | 22 |
| 49012 | 406 - RUB/CP SAN | 7046242N | 4 | 22 |
| 49024 | 406 - RUB/CP SAN | 7046242N | 3 | 22 |

## Riepilogo per macchina
| Macchina | Righe misurazione | Controlli distinti | Controlli conformi | Controlli non conformi | % controlli NC | Misurazioni NC | Articoli distinti |
|---|---:|---:|---:|---:|---:|---:|---:|
| 007 - ELMA MONO-FLEX DN8 | 20 | 1 | 0 | 1 | 100.0% | 14 | 1 |
| 089 - BIFLEX 11 ASS. AUT. FLEX DN8 | 72 | 18 | 0 | 18 | 100.0% | 27 | 2 |
| 090 - BIFLEX 10 ASS. AUT. FLEX DN13 | 60 | 7 | 0 | 7 | 100.0% | 33 | 4 |
| 093 - BIFLEX 3 ASS. AUT. FLEX DN8 | 84 | 21 | 4 | 17 | 81.0% | 27 | 1 |
| 094 - BIFLEX 4 ASS. AUT. FLEX DN8 | 40 | 10 | 10 | 0 | 0.0% | 0 | 1 |
| 095 - BIFLEX 5 ASS. AUT. FLEX DN6 | 8 | 2 | 2 | 0 | 0.0% | 0 | 2 |
| 098 - BIFLEX 8 ASS. AUT. FLEX DN8 | 68 | 13 | 0 | 13 | 100.0% | 47 | 2 |
| 402 - VALV./DET. | 30 | 6 | 6 | 0 | 0.0% | 0 | 1 |
| 406 - RUB/CP SAN | 111 | 5 | 5 | 0 | 0.0% | 12 | 1 |

## Dettaglio per macchina

### 007 - ELMA MONO-FLEX DN8
- Controlli distinti: **1**; non conformi: **1** (**100.0%**).
- Righe di misurazione: **20**; misurazioni non conformi: **14**.
- Articoli distinti controllati: **1**.
- Controlli per giorno: 2026-05-29: 1.
- Controlli non conformi per giorno: 2026-05-29: 1.
- Articoli più presenti: CDA6KW0258KGZM (20 righe).
- Principali misurazioni non conformi per articolo/caratteristica:
  - CDA6KW0258KGZM — Pressatura Lato 1 AQ: 7 misurazioni NC.
  - CDA6KW0258KGZM — Pressatura Lato 2 AQ: 7 misurazioni NC.

### 089 - BIFLEX 11 ASS. AUT. FLEX DN8
- Controlli distinti: **18**; non conformi: **18** (**100.0%**).
- Righe di misurazione: **72**; misurazioni non conformi: **27**.
- Articoli distinti controllati: **2**.
- Controlli per giorno: 2026-05-25: 1, 2026-05-27: 6, 2026-05-28: 5, 2026-05-29: 6.
- Controlli non conformi per giorno: 2026-05-25: 1, 2026-05-27: 6, 2026-05-28: 5, 2026-05-29: 6.
- Articoli più presenti: CDAJ6S0196DGZM (48 righe), CDAJ6W0196SGZM (24 righe).
- Principali misurazioni non conformi per articolo/caratteristica:
  - CDAJ6S0196DGZM — Pressatura Lato 1: 12 misurazioni NC.
  - CDAJ6W0196SGZM — Pressatura Lato 1 OPER: 7 misurazioni NC.
  - CDAJ6W0196SGZM — Pressatura Lato 2 OPER: 6 misurazioni NC.
  - CDAJ6S0196DGZM — Pressatura Lato 2: 2 misurazioni NC.

### 090 - BIFLEX 10 ASS. AUT. FLEX DN13
- Controlli distinti: **7**; non conformi: **7** (**100.0%**).
- Righe di misurazione: **60**; misurazioni non conformi: **33**.
- Articoli distinti controllati: **4**.
- Controlli per giorno: 2026-05-25: 1, 2026-05-27: 1, 2026-05-28: 4, 2026-05-29: 1.
- Controlli non conformi per giorno: 2026-05-25: 1, 2026-05-27: 1, 2026-05-28: 4, 2026-05-29: 1.
- Articoli più presenti: MHAAZW0590DHZM (24 righe), MHAJJW0790DHZM (24 righe), MDAZNK0483LGZM (8 righe), MHAJEW0800DHZM (4 righe).
- Principali misurazioni non conformi per articolo/caratteristica:
  - MHAAZW0590DHZM — Pressatura Lato 1 AQ: 5 misurazioni NC.
  - MHAJJW0790DHZM — Pressatura Lato 1 AQ: 5 misurazioni NC.
  - MHAAZW0590DHZM — Pressatura Lato 2 AQ: 5 misurazioni NC.
  - MHAJJW0790DHZM — Pressatura Lato 2 AQ: 5 misurazioni NC.
  - MDAZNK0483LGZM — Pressatura Lato 2 OPER: 4 misurazioni NC.
  - MDAZNK0483LGZM — Pressatura Lato 1 OPER: 2 misurazioni NC.
  - MHAAZW0590DHZM — Pressatura Lato 1 OPER: 2 misurazioni NC.
  - MHAAZW0590DHZM — Pressatura Lato 2 OPER: 2 misurazioni NC.
  - MHAJEW0800DHZM — Pressatura Lato 2 OPER: 2 misurazioni NC.
  - MHAJJW0790DHZM — Pressatura Lato 2 OPER: 1 misurazioni NC.

### 093 - BIFLEX 3 ASS. AUT. FLEX DN8
- Controlli distinti: **21**; non conformi: **17** (**81.0%**).
- Righe di misurazione: **84**; misurazioni non conformi: **27**.
- Articoli distinti controllati: **1**.
- Controlli per giorno: 2026-05-25: 1, 2026-05-27: 6, 2026-05-28: 8, 2026-05-29: 6.
- Controlli non conformi per giorno: 2026-05-27: 4, 2026-05-28: 8, 2026-05-29: 5.
- Articoli più presenti: CDA7JW0396KGGEB (84 righe).
- Principali misurazioni non conformi per articolo/caratteristica:
  - CDA7JW0396KGGEB — Pressatura Lato 2 OPER: 16 misurazioni NC.
  - CDA7JW0396KGGEB — Pressatura Lato 1 OPER: 11 misurazioni NC.

### 094 - BIFLEX 4 ASS. AUT. FLEX DN8
- Controlli distinti: **10**; non conformi: **0** (**0.0%**).
- Righe di misurazione: **40**; misurazioni non conformi: **0**.
- Articoli distinti controllati: **1**.
- Controlli per giorno: 2026-05-27: 4, 2026-05-28: 4, 2026-05-29: 2.
- Controlli non conformi per giorno: nessuno.
- Articoli più presenti: CDA6KF0297KLZM (40 righe).
- Misurazioni non conformi: nessuna.

### 095 - BIFLEX 5 ASS. AUT. FLEX DN6
- Controlli distinti: **2**; non conformi: **0** (**0.0%**).
- Righe di misurazione: **8**; misurazioni non conformi: **0**.
- Articoli distinti controllati: **2**.
- Controlli per giorno: 2026-05-29: 2.
- Controlli non conformi per giorno: nessuno.
- Articoli più presenti: AGKMYS0350LAZM (4 righe), ACGMYS0570WAZM (4 righe).
- Misurazioni non conformi: nessuna.

### 098 - BIFLEX 8 ASS. AUT. FLEX DN8
- Controlli distinti: **13**; non conformi: **13** (**100.0%**).
- Righe di misurazione: **68**; misurazioni non conformi: **47**.
- Articoli distinti controllati: **2**.
- Controlli per giorno: 2026-05-27: 1, 2026-05-28: 7, 2026-05-29: 5.
- Controlli non conformi per giorno: 2026-05-27: 1, 2026-05-28: 7, 2026-05-29: 5.
- Articoli più presenti: CDAF8W0368SGZM (64 righe), CHQDDS0300DMZM (4 righe).
- Principali misurazioni non conformi per articolo/caratteristica:
  - CDAF8W0368SGZM — Pressatura Lato 1 OPER: 17 misurazioni NC.
  - CDAF8W0368SGZM — Pressatura Lato 2 OPER: 15 misurazioni NC.
  - CDAF8W0368SGZM — Pressatura Lato 2 AQ: 9 misurazioni NC.
  - CDAF8W0368SGZM — Pressatura Lato 1 AQ: 5 misurazioni NC.
  - CHQDDS0300DMZM — Pressatura Lato 2 OPER: 1 misurazioni NC.

### 402 - VALV./DET.
- Controlli distinti: **6**; non conformi: **0** (**0.0%**).
- Righe di misurazione: **30**; misurazioni non conformi: **0**.
- Articoli distinti controllati: **1**.
- Controlli per giorno: 2026-05-26: 2, 2026-05-28: 2, 2026-05-29: 2.
- Controlli non conformi per giorno: nessuno.
- Articoli più presenti: 8246146 (30 righe).
- Misurazioni non conformi: nessuna.

### 406 - RUB/CP SAN
- Controlli distinti: **5**; non conformi: **0** (**0.0%**).
- Righe di misurazione: **111**; misurazioni non conformi: **12**.
- Articoli distinti controllati: **1**.
- Controlli per giorno: 2026-05-26: 1, 2026-05-28: 2, 2026-05-29: 2.
- Controlli non conformi per giorno: nessuno.
- Articoli più presenti: 7046242N (111 righe).
- Principali misurazioni non conformi per articolo/caratteristica:
  - 7046242N — 14 PF: 5 misurazioni NC.
  - 7046242N — 2.35 ±0,05: 2 misurazioni NC.
  - 7046242N — Ø10.65 ±0,05: 2 misurazioni NC.
  - 7046242N — Ø16 ±0,05: 2 misurazioni NC.
  - 7046242N — Ø8.45 ±0.05: 1 misurazioni NC.

## Note metodologiche
- Le righe del file rappresentano misurazioni/dettagli; i conteggi dei controlli sono stati deduplicati tramite `ID Controllo`.
- Un controllo è conteggiato come non conforme se almeno una riga associata ha `Esito controllo = Non conforme`.
- Il file normalizzato e il riepilogo tabellare sono disponibili rispettivamente in `reports/controlli_settimana_22_2026_normalizzati.csv` e `reports/riepilogo_macchine_settimana_22_2026.csv`.
