# R · Media ultimelor puncte, ținută în RAM (LAWA)

**Ce e:** în loc să păstrăm doar ultimul model, facem media greutăților ultimelor k puncte salvate (de exemplu 5, la câte 1.000 de
pași). Cât rata e mare, media e mai bună decât oricare punct singur: face cam ce face răcirea, dar fără s-o mai aștepți. Media o
poate ține și calcula procesorul, în RAM, fără să atingă placa.

**Sursa (deschisă):** Sanyal, Neerkaje, Kaddour, Kumar, Sanghavi — *Early Weight Averaging meets High Learning Rates for LLM
Pre-training* (arXiv 2306.03241, 2023), https://arxiv.org/html/2306.03241v2 — citit ~75 % din text (anexele doar din rezumat,
nefolosite; licența nu am văzut-o pe pagină).

**Câștigul raportat și la ce mărime:** media uniformă a ultimelor k = 5 puncte (Alg. 1). Pierderea la 70.000 de pași (Fig. 1):
GPT-2 125 M 2,963 → **2,917** (EMA 2,949, SWA 2,952), 355 M 2,855 → 2,819, 770 M 2,977 → 2,908; la Pythia 1 – 12 mld., câștiguri
mai mici. Câștigul e mare la început și la rată mare (6e-3 față de 6e-4, Fig. 2) și **scade spre final**, când rata coboară (§4.1;
la Pythia 6,9–12 mld. doar „mici” la sfârșit, §4.2). Media e „un înlocuitor al coborârii ratei” (§4.1). Hägele 2024 (vezi
`R-lant-nopti.md`, §4.1) confirmă: media pe rată constantă ajută mult, dar **nu ajunge** la răcirea adevărată.

**La noi (socoteala `probe/retete.py`, P-R1):** k = 5 puncte de 12 × 768 în f32 = **1,83 GiB** de RAM (16 × 768: 2,35; 26 × 768:
3,67) din cei 128 GB; un punct copiat jos în ~32 ms la 11.780 MB/s (OS, `PROBE-1.md`) = 0,02 % din timp la un punct pe 1.000 de pași.

**Ce cere de la motor:** doar copierea greutăților în RAM la câte N pași (există deja punctul de control) + o medie pe procesor
(scrisă de noi, adunări simple). Nicio operație nouă pe placă.
**Costul:** aproape zero la placă; RAM puțin. Dar Kronos răcește oricum fiecare noapte până la 0, unde câștigul mediei dispare.
**Riscuri:** la sfârșitul unei nopți răcite câștigul e probabil în zgomot; folosul real apare doar dacă trecem la **lanțul de nopți**
(punctele de la vârf, unde media ar da o notă „de mijloc de lanț” fără ramură de răcire) — și acolo Hägele arată că rămâne sub
răcire. Media nu se dă mai departe ca model de antrenat (m, v nu se potrivesc cu greutățile mediate).

**Proba mică pe procesor (fără placă):** dacă Kronos păstrează mai multe puncte din *aceeași* noapte, din palier: media ultimelor 5
față de cel mai bun punct singur dintre ele, notate pe procesor (română, ca la notarea obișnuită). **Pragul:** media ≤ cel mai bun
punct − 0,003 (zgomotul la 60 min, C-171). Pe 4 × 256: același lucru pe punctele de palier ale brațului B din `R-lant-nopti.md`.

**Verdict: MAI TÂRZIU** — doar împreună cu lanțul de nopți (acolo devine nota ieftină de la vârf). Pe rețeta de azi, cu răcire la 0
în fiecare noapte, lucrarea însăși spune că la final câștigul se stinge.
