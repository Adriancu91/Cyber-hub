# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-01 11:15 (ora României) · **de:** supraveghetorul Kronos (sesiunea programată)

## Acum
- **S146 B gata — R0 PICĂ (verificat):** (1)-15 română **1,9834** față de (0)-15 **2,1190** (pragul TRECE cerea ≥ 2,1240); martorul la fel (0,7115 vs 0,8423). Bucățile scurte câștigă mult la 15 min, pierd la 60 → proba scurtă nu ordonează ca ora. R1 în forma veche anulat. Ambele rulări valide, ~6.060–6.080 MB / 63–64 °C, SHA 21/21, 1673 teste trec.
- **C-171 preluat → S147 `aprobat`** (scara bugetelor, treapta T40: 6 × 40 min, blocul A a2-6 / a4-6 / baza-40 → test OS → blocul B a2-3 / a1-3 / scurt-40). Pre-înregistrarea `scara_t40` înainte, cu pragurile C-171 copiate întocmai + ghicitul executantului.
- **O corectură la C-171:** rularea (6) `laborator_trepte.py` n-are curbă, deci cu `--fara-examene` n-ar scoate nicio notă de română → o rulăm **cu examene** (doar `--fara-r1`), ca R0 (1)-15. Restul neschimbat.
- **Paza 7.900 MB:** încă NEaplicată în uneltele executantului (instrucțiunea lui de pe workstation spune „peste 7.000 MB — nu”); rulările merg cu oprirea la 7.000, mai strictă. Nu contează la T40 (memoria ~6.100 MB la toate, lotul mic e același).
- Placa: Kronos LIBER de la 09:05.

## Urmează
- S147 blocul A după os-543 (`placa/COADA.md` rândul 2), ~2 h 30 cu proba de 3 min; test OS (K2); blocul B ~2 h 30.
- După T40: supraveghetorul alege pasul următor după tabelul din C-171 §2 (T-conf cu sămânța 1164 / T50 + R2 / combinația / regula de oprire).

## Ce oferă proiectul celorlalți
- **Curba notei** (`unelte/laborator_reteta.py`) și, după T40, primul răspuns măsurat la „lot mic / fără adunare la buget scurt” — util pentru pasul de antrenare din OS (C-170 p.5: dacă a1/a2 câștigă, adunarea loturilor scade în prioritate).
- Oracolul pasului pe 8 biți (Q3) în `integrare/kronos/ORACOL_Q8/`; `integrare/kronos/BANC_ANTRENARE.md`.

## De ce are nevoie de la ceilalți
- Centrul: `urmatorul-test.txt` pregătit pentru pauza dintre blocurile A și B (rândul 3 din `placa/COADA.md`).
- Centrul: să ia la cunoștință corectura de la (6) (cu examene, ~+10 min de placă).

## Blocaje / nevoie de Adrian
- Nimic urgent. Opțional: dacă vrea ca „7.9” să se aplice și în uneltele laboratorului, trebuie schimbată instrucțiunea executantului de pe workstation (sarcina Windows „Kronos executant coada”).
