# Dispecerul, etapa 1 — starea, doar citire (C-207)

Schița: `studiu/2026-12-22_dispecer/SCHITA.md`. Aprobat de Adrian: doar etapele 0 și 1 (22 dec 18:08).

## Ce face
Un program fără Claude (`stare.py`) adună într-un singur loc:
- **sesiunile**: activ / inactiv / tăcut, ultimul semn, la ce lucrează;
- **placa și workstation-ul**: OS sau Windows, coada OS, Kronos;
- **rezultatele**: ultimele note, verdicte, recordul;
- **TUF**: încărcarea, discul, bucla de teste, releul, dacă OS-ul e legat;
- **alarmele**;
- **jurnalul zilei**.

Mai scrie și **fișe de context** pe categorii.

Citește doar:
- hub-ul: face `git fetch` și se uită numai în `origin/*`, fără să atingă copia de lucru;
- jurnalul releului, bucla de teste și discul TUF.

**Nu scrie nimic nicăieri.**

## Cum se folosește
| Cine | Unde | Ce |
|---|---|---|
| TUF, în terminal | `python3 stare.py` · `stare.py jurnal` · `stare.py context puntea` · `--json` | același text |
| Centrul | unealta MCP `stare` (cu `parte`) și `context` (cu `categorie`), la adresa publică a releului `/dispecer` | OAuth ca la punte, „Da” pe pagina de acord din tailnet; tokenul merge **doar** pe `/dispecer` |
| Adrian | pagina `/dispecer` pe portul telefonului (doar în Tailscale) | butoanele Stare, Placa, Rezultate, Jurnalul zilei, Alarme, Context, Cheamă centrul — doar legături de citit |

Adresele nu se scriu în hub. Laboratorul i le dă lui Adrian direct.

## Ce nu face încă
- **Cheamă centrul** nu trezește centrul. Centrul e o conversație claude.ai, iar un program nu o poate trezi. Butonul spune asta cinstit.
- Trezirea sesiunilor Claude Code merge prin mesaj (etapa 0: TUF → Kronos în sub 1 minut), dar ține de etapa 2, încă neaprobată.

## Probe
`../releu/proba-dispecer.py`: **28 / 28**. Verifică:
- OAuth pe adresa nouă; tokenul legat de adresa lui, în ambele sensuri; reînnoirea nu-l poate muta;
- MCP în ambele revizii, ca la punte;
- pagina: fără scripturi și fără formulare; o vedere străină nu intră în pagină;
- jurnalul nu are tokenuri și nici conținut;
- fără `--dispecer`, adresa nu există.

`proba-punte.py` (47 / 47) și `proba-releu.py` trec neschimbate.

## Pornirea pe TUF
Releul primește `--dispecer`, iar serviciul are argumentul în `releu-telecomanda.service`. Copierea serviciului și repornirea releului se fac **doar cu „da”-ul lui Adrian**.

## Cum măsurăm câștigul (schița, §8)
Pe o săptămână, înainte și după ce centrul folosește unealta `stare`:
- câte treziri „nimic nou” are centrul;
- câte apeluri face centrul la o trezire.

Le numără centrul, din jurnalul lui. Releul scrie fiecare apel al Dispecerului în `~/releu/jurnal.txt`, cu un rând `dispecer:`.
