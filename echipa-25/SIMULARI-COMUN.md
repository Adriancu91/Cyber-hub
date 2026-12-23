# Echipa 25 — regulile comune ale simulărilor (e25-sim-a, e25-sim-b)

- **Unelte:** Python + PyTorch pe procesor. **Text:** Wikipedia în română (public, CC BY-SA), o bucată de cel mult ~30 MB, adusă de un program cu manifest; dacă nu se poate, textele românești din Universal Dependencies. Împărțire **pe articole întregi**: antrenare / probă nevăzută.
- **Modelul de bază:** forma lui Kronos micșorată (poziții învățate, LayerNorm, GELU, cap legat, AdamW), 4 straturi × 256, fereastră 128, vocabular 4.096 făcut din textul de antrenare. Măsura: biți pe octet pe proba nevăzută (mai mic = mai bine).
- **Zgomotul:** linia de bază se rulează de 2 ori, cu semințe diferite. O diferență mai mică decât de două ori zgomotul se scrie „nedovedit”.
- **Timp egal:** brațele se compară la același buget (pași sau secunde, cum scrie proba), pe aceeași mașină, pe rând.
- Fiecare braț: cel mult 20 de minute; după fiecare, rezultatul în `rezultate/<proba>/<brat>.json` (mic) și commit.
- Înaintea fiecărei probe: `PREDICTIE.md`. După: `REZULTAT.md` — tabelul, zgomotul, verdictul după pragul scris, ce n-a mers, **ce nu spune proba**. Totul e SIMULARE pe un model mic: nu promite nimic pentru Kronos.
- **Paza liniei de bază (centru, 23 dec 19:25):** înaintea oricărei comparații, arată că linia de bază învață cum trebuie — pierderea scade lin și, dacă ai două mărimi, cea mare o ajunge și o întrece pe cea mică **până la capătul bugetului** (îndreptat de centru, 23 dec 23:08: un model mai mare poate porni mai încet; dacă încrucișarea vine târziu, lungești bugetul dinainte, nu judeci brațele înaintea ei). Altfel te oprești și cauți greșeala (azi, într-un studiu al lui Adrian, o pornire a pozițiilor de ~50 de ori prea mare a umflat un câștig). Dacă ai găsit o greșeală după ce ai dat cifre: spui limpede că cifrele vechi nu mai sunt valabile, notezi abaterea înaintea rezultatelor noi și păstrezi rulările vechi separat.

