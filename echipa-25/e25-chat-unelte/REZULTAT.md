# REZULTAT — e25-chat-unelte (28 dec 2026, 19:23; SIMULARE pe procesor, doar texte inventate)

Față de `PREDICTIE.md` (scrisă la 19:17, înainte de cod):
1. Fără dependențe, fără avertismente la compilare — **ținut** (`cargo build`: 0 avertismente).
2. „Cel puțin 12 teste; 1–3 pică la prima rulare” — **greșit în bine**: 19 teste, toate au trecut din prima
   (rularea de la 19:21). Al 20-lea test a venit cu lărgirea cititorului (literă mică, spațiu înaintea celor două
   puncte), notată în `FORMA.md`; a trecut și el din prima.
3. Exemplul de mână: 3 lăsate, 1 îndreptată, 2 scoase (una prin răspuns gol), 1 adăugată, rata 3/6 = 500 la mie — **ținut** (t03).
4. O pereche mutată schimbă doar „mutate” (= 1) — **ținut** (t04).
5. Fișier neschimbat: rata 0; două fișiere goale: toate 0, rata `null`, cod 0 — **ținut** (t02, t10, t19).
6. Două rulări dau aceleași fișiere la octet — **ținut** (t19).
7. SHA-256 cu valorile din standard (șirul gol, „abc”, mesajul de două blocuri) — **ținut** (t01); în plus, suma
   scrisă de unealtă pentru un fișier de probă a fost aceeași cu cea dată de `sha256sum`.

Regulile din `FORMA.md` (N, P1, P2, pragul de un sfert, minimul de 4 cuvinte) nu au fost schimbate după rulări.
Ce rămâne nemăsurat: niciun fișier adevărat scos din chat (nu există încă), deci nicio rată adevărată.
