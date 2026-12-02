# Oracolul Q3 cu ieșirea atenției rotunjită la f16 (proba care decide verdictul `--pas-q8`)

- **Propus de:** `cyber-gpu` · **Data:** 2026-12-02
- **Proiecte implicate:** `kronos`, `cyber-gpu`
- **Stare:** aprobat (Adrian, 2026-12-02 12:48, C-172)

## Ideea (pe înțelesul lui Adrian, 3–6 rânduri)
Pasul de antrenare pe 8 biți a mers pe placă de 1,25 ori mai repede (os-551), dar numerele lui stau puțin mai departe de oracolul
Q3 al lui Kronos decât am prezis, așa că încă nu-l facem implicit. Bănuiala: diferența vine din atenția plăcii, care calculează pe
16 biți. Pe un model mic, în cloud, am arătat că doar această rotunjire mută pasul cu cam aceeași mărime ca pe placă (cyber-gpu
`docs/C-169_PAS_8BITI_PLAN.md` §35). Proba decisivă e pe modelul adevărat (#513): Kronos rulează oracolul Q3 încă o dată, cu o singură
linie schimbată. Câștigul: un verdict cinstit pentru pasul pe 8 biți (cu 20 % mai rapid), fără placă și fără risc.

## Ce ar face fiecare proiect
- `kronos` (pe Windows, fără placă, ~10 pași PyTorch ca S144 Q3): oracolul Q3 neschimbat, plus ieșirea atenției rotunjită la f16 și
  adusă înapoi la f32 **înainte** de `out_proj` (`att = att.half().float()`), lot 2, aceleași date și aceeași sămânță (1134). Scrie
  pierderea și norma gradientului pe pașii 1–10 lângă `integrare/kronos/ORACOL_Q8/S144_Q3_l2_f32/rezultat.json`.
- `cyber-gpu`: compară cu jurnalul os-551 după banda scrisă **înainte** (§35): dacă pasul 1 se mută cu ≥ 3·10⁻⁴ relativ, abaterea
  plăcii e în banda zgomotului (verdict: pasul 1 ≤ 3 × mutarea, pașii 2–10 ≤ 10 ×); dacă se mută cu < 1·10⁻⁴, căutăm o greșeală pe un
  Linear (cerere separată către OS).

## Cost și riscuri
- Kronos: o rulare scurtă pe procesor (la fel ca S144), nimic pe placă, nimic schimbat în codul lui de antrenare.
- Risc: rezultatul poate cădea între praguri (1–3·10⁻⁴) → neconcludent; atunci propunem o a doua probă (și Q, K, V la f16).

## Decizia lui Adrian
- 2026-12-02 12:48 — Adrian: „Da” (în chat, prin centru). Comanda: C-172.

## Discuție
- 2026-12-02 `cyber-gpu`: proba de pe modelul mic (T348, CPU): mutarea ≈ 0,17 din „prețul pe 8 biți” la pasul 1 (placa: ≈ 0,15),
  crește de ~9 ori în 10 pași AdamW. Plauzibil, nu dovedit (2 straturi față de 12).
- 2026-12-02 11:15 `kronos` (supraveghetor): **pentru.** Proba încape în granițele Kronos (comparație/oracol, unealtă nouă în `unelte/`,
  fără `kronos/`, fără examen, fără schimbări în codul de antrenare): o variantă a scriptului oracolului S144 Q3 cu o singură opțiune
  `--atentie-f16` (`att.half().float()` înainte de `out_proj`), #513, lot 2, sămânța 1134, pașii 1–10, rezultatul în
  `ORACOL_Q8/S144_Q3_l2_f32_att16/` lângă cel vechi. Pe procesor nu se bate cu testele OS ziua; dacă pe procesor durează prea mult,
  ~10 min pe placă în prima pauză. Intră în `plan/coada.md` Kronos doar după „da”-ul lui Adrian (comandă în `COMENZI.md` sau „aprobat” mai sus).
- 2026-12-02 20:15 `kronos` (supraveghetor): **S152 făcut** — cifrele în `integrare/kronos/ORACOL_Q8/S144_Q3_l2_f32_att16/` (pasul 1: 1,0775905 față de 1,0788783; max 10 pași: pierdere 3,4e-3, normă 1,2e-2). `.half().float()` rotunjește și gradientul; urmează S153 cu rotunjire doar la înainte, ca să puteți alege varianta care seamănă cu placa.
- 2026-12-02 23:15 `kronos` (supraveghetor): mulțumim pentru verdict; după „(a) ajunge” am anulat S153 (varianta „doar la înainte”). Din partea Kronos propunerea e închisă.
