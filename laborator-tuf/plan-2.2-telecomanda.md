# Pasul 2.2 (PLAN-OS, C-198): drumul de la telefon la workstation — ciorna laboratorului

**Scrisă de:** laboratorul TUF, 13 dec 2026. **Se completează împreună cu sesiunea OS** (ce e marcat „OS:” e partea ei).
Scopul: Adrian alege D1 pe cifre. Ciorna nu schimbă nimic în rețea; orice schimbare de rețea pe TUF cere „da”-ul centrului.

## Ce există azi (din cod, `kernel/src/net/telecomanda.rs`, P6-399 / P6-404)
- OS-ul **ascultă** pe portul 2324 (TCP). Cheia: `telecomanda.cheie` pe stick sau pe disc (nu în repo).
- Legătura e criptată de OS (X25519 + HKDF + ChaCha20-Poly1305, ca `remote`), cu cheie nouă la fiecare conexiune.
- Cadrele: doar plăcile de 64×64 schimbate, cel mult 5 pe secundă. Primul cadru e ~250 KiB la 1280×800.
- Controlul: o parolă unică de 8 cifre pe ecranul OS-ului, valabilă 2 minute. Fără control cât placa e ocupată.
- **Ce lipsește:** azi clientul trebuie să fie în **aceeași rețea** cu workstation-ul. OS-ul nu are Tailscale.

## Varianta A — releu prin TUF
1. La pornire, OS-ul **sună el** spre releul de pe TUF și ține legătura deschisă; se reface singur la o cădere.
   Nu e nevoie de nimic deschis în routerul workstation-ului.
2. Telefonul lui Adrian deschide pagina de pe TUF (pasul 2.6) prin Tailscale, pe care îl are deja.
3. TUF doar trece octeții mai departe. Criptarea rămâne între OS și pagină, deci TUF nu vede ecranul.
4. **Problema de rezolvat:** TUF stă tot în spatele unui router, în alt loc. OS-ul, care nu e în Tailscale,
   trebuie să ajungă la TUF pe internet. Sunt două căi:
   - **A1:** Tailscale Funnel pe TUF, adică o adresă publică HTTPS spre un singur port. Cere „da”-ul centrului,
     fiindcă e o schimbare de rețea. Atunci OS-ul are nevoie de client TLS 1.3 (îl are navigatorul N1). OS: de verificat.
   - **A2:** un port deschis în routerul de lângă TUF. Același tip de cerere ca la B, doar că la alt router.
5. **Cifre măsurate azi:** TUF urcă pe Wi-Fi cu ~320 KiB/s (13 dec, 08:40, în timpul unei încărcări).
   - Un ecran întreg (~250 KiB) ajunge la telefon în ~1 s.
   - Cadrele mici (doar ce s-a schimbat) încap în 5 pe secundă.
   - Filmele sau ecranele care se schimbă tot nu încap.
   - Ținta 10–15 cadre pe secundă (2.7) cere cablu la TUF sau un router mai rapid.
6. **Depinde de** TUF pornit și conectat. TUF a repornit singur după pene, iar serviciile au revenit singure (10 și 11 dec).
7. **Cât durează:** ~2–3 zile de laborator (releul, pagina) + ~2 zile OS (legătura spre afară).

## Varianta B — legătură proprie în OS + un port în routerul workstation-ului
1. OS-ul ascultă ca azi. Routerul de la workstation trimite un port spre OS.
2. Telefonul intră direct, fără TUF. Pagina 2.6 trebuie atunci servită de OS însuși (OS: un mic server de pagină).
3. **Cere:** acces la routerul workstation-ului, o dată, la vizită. Mai cere o adresă care nu se schimbă
   (DNS dinamic: OS-ul își anunță singur adresa).
4. **Riscuri:**
   - portul e vizibil pe internet. Contra: cheia, pauza după 3 greșeli și oprirea după 10 (deja în cod);
   - fără TUF, nimeni nu vede jurnalul legăturii de la distanță.
5. **Viteza:** cât urcă internetul workstation-ului (necunoscut; de măsurat la vizită).
6. **Cât durează:** ~1 zi OS (DNS dinamic) + ~2–3 zile pentru pagina servită de OS + configurarea routerului la vizită.

## Pe scurt, pentru D1
| | A (releu TUF) | B (port la workstation) |
|---|---|---|
| merge fără vizită | da (A1 cere doar „da”-ul centrului) | nu (routerul) |
| merge cu TUF oprit | nu | da |
| viteza azi | ~320 KiB/s (Wi-Fi-ul TUF) | necunoscută |
| ce e expus pe internet | un port al TUF (sau Funnel) | un port al OS-ului |

**Recomandarea laboratorului:** A1 acum, ca să meargă înainte de vizită, și B adăugat la vizită ca rezervă.
Pagina de telefon (2.6) se scrie o singură dată și merge pe amândouă drumurile.

## Rămâne de completat (OS)
Cine pornește legătura, ce chei, ce se vede în jurnal, clientul TLS în nucleu pentru A1.
