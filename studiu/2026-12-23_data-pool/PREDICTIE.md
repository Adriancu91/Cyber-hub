# Proba „Data Pool” — predicția, scrisă ÎNAINTEA cifrelor (23 dec 2026, ~00:55)

Date: Wikipedia în română (copia din 1 nov 2023, aceeași ca la Kronos), un pasaj pe articol (titlul + primele ~600 de caractere).
Întrebări: `ec1/conv_tinut_deoparte.jsonl` (1.500, cu subiectul = titlul articolului și cheia răspunsului), împărțite 750 pentru învățare / 750 nevăzute; plus `examen_tipuri_noi.json` ca probă pe tipuri noi.
Măsura principală: articolul bun în primele 3 (din toate articolele). A doua: cheia răspunsului apare în textul primelor 3.

Ghicitul meu:
- V0, căutarea simplă (BM25): 85–92 %.
- V1, fluxul fără învățare (2–3 treceri, cu amortizare): între −2 și +2 puncte față de V0 (la întrebări cu nume proprii fluxul ajută rar).
- V2, fluxul + învățarea din cele 750 de teste: +1 … +4 puncte pe întrebările nevăzute de același fel; creștere în primele 2–3 runde, apoi plafon. Pe tipuri noi: ~0.
Regula de judecată: „învățarea merge” dacă V2 > V1 cu cel puțin 1,5 puncte pe nevăzute (≈ 11 întrebări din 750) și curba pe runde nu scade. „Fluxul merge” dacă V1 ≥ V0. Sub aceste praguri: nu s-a dovedit.
