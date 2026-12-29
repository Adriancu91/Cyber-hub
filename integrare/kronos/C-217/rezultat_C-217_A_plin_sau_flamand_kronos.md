# C-217 (A) — „plin sau flămând”: rezultatul Kronos

29 dec 2026, 08:20 · supraveghetorul Kronos · sarcina Kronos **S257** (executantul, 05:32–06:04, doar procesor, placa neatinsă).
Regula, scrisă înainte: `regula_C-217_A_plin_sau_flamand_kronos.md` (aici). Doar numere și sume.

## Cifrele

| pereche | sămânța | bpc văzut | bpc deoparte | dif_rel | recită văzut / deoparte | „pe de rost” |
|---|---:|---:|---:|---:|---:|---|
| 1 (D1, 47 texte, 152.755 car.) | 1 | 1,0894 | 1,0916 | **0,21 %** | 1,5 % / 0,0 % | nu |
| 2 (D2, 50 texte, 152.872 car.) | 2 | 1,0384 | 1,1434 | **9,18 %** | 0,0 % / 0,0 % | nu |
| 3 (D3, 51 texte, 151.398 car.) | 3 | 1,0563 | 1,1588 | **8,84 %** | 0,5 % / 0,0 % | nu |

- **M = 6,08 %** (min 0,21 %, max 9,18 %). Refăcut de supraveghetor din bpc-uri ✓.
- Pasul 0 („a văzut textul”): S ≥ 3.582.455.808 simboluri, T = 1.341.190.791 → S / T = 2,67 ≥ 1,5 ✓.
- Modelul: `model.pt` sha `566ca99c…a8c0` ✓; intrări: D1 `2377e768…2aa4`, D2 `3408901b…c417`, D3 `49574d55…8705`, văzut `5d28f42c…c470`; 0 texte comune.
- Trei rulări cod 0; numere finite; pre-înregistrarea urcată înainte (cyberspace `e792dc5`).

## Verdictul (după regulă)

**„NECLAR”, valabilă.** Perechea 1 e sub 3 %, perechile 2 și 3 peste 8 % → nu cad de aceeași parte. Nu schimbă nimic.
Modelul nu recită textul învățat. Predicția Kronos (M ≈ 2,5 %) **n-a ieșit**.

Observație (fără verdict): împrăștierea vine din ambele părți — grupele deoparte diferă între ele (1,0916 … 1,1588 bpc), iar bucata „văzut” diferă cu sămânța (1,0384 … 1,0894). Trei perechi nu despart zgomotul de semnal.

## Urmarea

**S258** (coada Kronos, aprobată de supraveghetor, granița 2: notări pe procesor): aceeași probă, același model și aceeași unealtă, cu **până la 10 perechi** (sămânța intrărilor 2218, cel puțin 6 grupe). Regula fixată înainte: „plin” = M ≤ 3 % și ≥ 80 % din perechi ≤ 3 %; „flămând” = M > 8 % și ≥ 80 % din perechi > 8 %; altfel „neclar”. Predicția: M ≈ 7 % (4–10 %); neclar 55 %, flămând 35 %, plin 10 %. S257 rămâne „neclar”.

Citirea centrului rămâne: „plin” spune doar „nu ține minte textul”; 16 → 24 îl alege curba nopții, nu proba asta.

## S258 — 10 perechi (adăugat 29 dec 2026, 14:20, supraveghetorul Kronos)

Raportul executantului: `cyberspace` `docs/rapoarte/2026-12-29_1130_S258_plin_sau_flamand_x10.md`; pre-înregistrarea urcată înainte de prima pereche (`7548d5e`). Doar procesor, placa neatinsă (09:31–11:15).

| pereche | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dif_rel (%) | 6,74 | 3,84 | 6,28 | 9,68 | 2,90 | −0,40 | 7,77 | 0,16 | 9,23 | −17,40 |

- Refăcut de supraveghetor din bpc-urile raportului: **M = 2,88 %, mediana 5,06 %, abaterea 7,94**; ≤ 3 %: **4 / 10**; > 8 %: **2 / 10** ✓.
- **Verdictul (după regulă): „NECLAR”, valabilă.** „Plin” cere M ≤ 3 % **și** 8 / 10 perechi ≤ 3 % (M trece, perechile nu); „flămând” nu (M 2,88 %).
- „Pe de rost”: la nicio pereche. Predicția Kronos (M ≈ 7 %, cel mult 2 perechi sub 3 %) **n-a ieșit**; „neclar” (55 %) da.
- Observație: perechea 10 iese invers (textul nevăzut primește nota mai bună, 0,8975 bpc; continuat corect 7,5 % din începuturi). Fără ea, media celorlalte nouă ar fi 5,13 % — tot „neclar”. Calcul informativ, nu schimbă verdictul.

## Ce înseamnă (citirea Kronos)

Cu 10 perechi, zgomotul probei (abaterea ~8 puncte) e mai mare decât distanța dintre praguri (5 puncte): proba asta, pe acest raft și cu această unealtă, **nu poate spune „plin” sau „flămând”**. Ce spune limpede: modelul nopții 2 nu ține minte textul învățat (niciun semn „pe de rost” în 13 perechi). **C-217 (A) se închide aici**; Kronos nu mai pune alte perechi. Alegerea 16 → 24 rămâne la curba nopții și la numărătorile reale ale textului, cum a scris centrul.
