# Fișa R-releu — releul fără al doilea calculator (surse publice + citirea codului OS, 2026-12-24)
**Ce e:** ideea lui Adrian (`idei/2026-12-24-adrian-releul-in-os.md`): legătura din afară spre OS fără laptop. Fișa spune, din
documentații publice, ce cere fiecare variantă. Nimic despre releul de azi; nicio adresă, niciun aparat.
**Surse (deschise de mine; toate adresele în `PROVENIENTA.md`):** [P] wireguard.com/protocol; [W] Donenfeld, „WireGuard”, NDSS 2017;
[N][K][T][D] articolele și documentațiile Tailscale (NAT, chei, `controlbase`, releele DERP, tipurile de legătură) — un exemplu public
de rețea privată, ales de mine; [L] Let's Encrypt, „Challenge Types”; [A] RFC 8555 (ACME, 2019); [C] RFC 6598 (2012).

## (1) Varianta 1 — OS-ul intră singur într-o rețea privată de tip WireGuard cu server de coordonare
Ce avem vine din citirea rapidă a codului `cyber-universe`, deci „probabil”.
- **Tunelul** [P][W]: doar UDP; schimb de chei Noise IK (`Noise_IKpsk2_25519_ChaChaPoly_BLAKE2s`), un dus-întors; mesaje de 148 / 92 / 64
  de octeți (socoteala mea din structuri), apoi pachete cu antet de 16 + etichetă de 16. Linux: sub 4.000 de rânduri (lucrarea).
  **Avem:** X25519, ChaCha20-Poly1305, HKDF, HMAC, BLAKE2b, UDP. **Lipsesc:** BLAKE2s, XChaCha20 (la „cookie”), Noise IK, ceasurile de
  reînnoire, o placă de rețea virtuală prin care TCP-ul nostru să meargă prin tunel (stiva OS e doar IPv4).
- **Înscrierea** [K][T]: cheia mașinii (o dată) + cheia nodului (la fiecare logare, printr-o adresă deschisă de om la furnizorul de
  identitate); legătura cu serverul: Noise IK după o schimbare de protocol din HTTP; serverul dă cheile publice ale celorlalți, adresele,
  regulile, releele. **Formatul dinăuntru (cererile, fluxul de „hartă”) nu l-am găsit descris în documentații, doar în codul lor** →
  riscul principal: regula noastră („doar descrieri publice, nimic copiat sau tradus”) poate să nu lase loc aici.
- **Ocolirea routerului** [N][D]: STUN (adresa noastră văzută din afară), schimbul adreselor prin coordonare, trimitere simultană din
  ambele părți, mesaje de probă; la NAT „greu” sau UDP blocat nu merge direct → **releele** [D]: HTTPS, duc pachete deja criptate;
  legăturile pornesc prin releu și apoi încearcă direct. **Avem:** clientul TLS 1.3, TCP, DNS, DHCP. **Lipsește:** încadrarea releului.
- **Estimarea mea cinstită:** tunelul 2–3 sesiuni OS, ocolirea 2–3, releul 1–2, înscrierea + coordonarea 3–5 (dacă se poate fără cod
  străin): **~8–13 sesiuni OS**, plus probe pe aparat. Rămânem dependenți de serverul de coordonare și de releele lui.

## (2) Varianta 2 — OS-ul ascultă direct
- **Certificatul** [A][L]: cont ACME cu pereche de chei → comandă → dovada domeniului → CSR → descărcare; cereri semnate JWS peste HTTPS.
  Dovada: http-01 doar pe portul 80, tls-alpn-01 pe 443, dns-01 printr-un TXT (are sens doar cu API la furnizorul DNS).
- **Lipsesc în OS (probabil):** serverul TLS (avem doar clientul), semnătura ECDSA (avem doar verificarea), CSR, JWS, server HTTP: ~4–6
  sesiuni OS. **Adrian:** un domeniu, o ușă în router, un nume care urmează adresa de acasă când se schimbă.
- **Adresa împărțită** [C]: furnizorii pot folosi 100.64.0.0/10 între ei și client (NAT „de operator”); atunci n-ai ce deschide în router
  și varianta cade. Nu știu ce are Adrian. Workstation-ul ar sta cu fața la internet: cea mai mare deschidere dintre toate.

## (3)–(4) și tabelul
- **3. Releu de rezervă:** OS-ul încearcă releele pe rând (~1 sesiune OS); al doilea releu pe un aparat mereu pornit. Scapă de „un singur
  punct care cade”, nu de „al doilea aparat”. **4. Releul mutat pe un aparat mic, mereu în priză:** 0 sesiuni OS; Adrian pregătește aparatul.
| | depindem de | sesiuni OS | ce face Adrian | ce se deschide spre afară |
|---|---|---|---|---|
| 1 | serverul de coordonare + releele lui | ~8–13 + probe | o logare | nimic nou (legătură ieșită) |
| 2 | domeniu, DNS, ACME, router | ~4–6 | domeniu, router, poate DNS | workstation-ul, direct |
| 3 | al doilea aparat (oricare din două) | ~1 | al doilea releu | nimic nou |
| 4 | aparatul mic | 0 | cumpără, mută | nimic nou |

**Verdict:** **acum 4** (apoi 3, cu laptopul ca rezervă): cel mai puțin lucru, nimic nou deschis, scapă de baterie. **1 mai târziu:**
frumoasă, dar mare și cu o parte nedescrisă public. **2 nu:** deschide workstation-ul și poate cădea la adresa împărțită.
**Ce nu știu:** dacă rețeaua lui Adrian e de felul exemplului; dacă legătura de acasă are adresă publică; cât de stabil e formatul de
coordonare. Proba mică pe procesor: aici nu ajută la alegere; la varianta 1, prima ar fi BLAKE2s + Noise IK pe vectorii de test publici.
