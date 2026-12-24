# Fișa R-releu — releul fără al doilea calculator (4 variante; citire de surse publice + citirea codului OS, 2026-12-24)
**Ce e:** ideea lui Adrian (`idei/2026-12-24-adrian-releul-in-os.md`): să nu mai depindem de laptop pentru legătura din afară
spre OS. Fișa spune, din documentații publice, ce cere fiecare variantă. Nimic despre releul de azi; nicio adresă, niciun aparat.
**Surse (deschise de mine):** [P] wireguard.com/protocol; [W] Donenfeld, „WireGuard” (NDSS 2017), wireguard.com/papers/wireguard.pdf;
[N] tailscale.com/blog/how-nat-traversal-works (2020); [T] pkg.go.dev/tailscale.com/control/controlbase; [K] tailscale.com/blog/tailscale-key-management (2021),
tailscale.com/docs/concepts/node-keys + control-data-planes; [D] tailscale.com/docs/reference/derp-servers, connection-types, stun-protocol;
[L] letsencrypt.org/docs/challenge-types; [A] RFC 8555 (ACME, 2019); [C] RFC 6598 (2012). Exemplul de rețea privată e unul public, ales de mine.

## (1) Varianta 1 — OS-ul intră singur într-o rețea privată de tip WireGuard cu server de coordonare
Bucățile, ce spun sursele, ce avem (citire rapidă a codului `cyber-universe`, deci „probabil”):
- **Tunelul** [P][W]: doar UDP; schimbul de chei Noise IK (`Noise_IKpsk2_25519_ChaChaPoly_BLAKE2s`), 1 dus-întors; mesaje de
  148 / 92 / 64 de octeți (socoteala mea din structurile publicate), apoi pachete cu antet de 16 octeți + etichetă de 16. Unelte:
  Curve25519, ChaCha20-Poly1305, BLAKE2s, HKDF, XChaCha20-Poly1305 (la „cookie”). Lucrarea: implementarea Linux sub 4.000 de rânduri.
  **Avem:** X25519, ChaCha20-Poly1305, HKDF, HMAC, BLAKE2b, UDP. **Lipsesc:** BLAKE2s, XChaCha20, Noise IK, ceasurile de reînnoire,
  o „placă de rețea” virtuală prin care TCP-ul nostru să meargă prin tunel (stiva OS e doar IPv4).
- **Înscrierea aparatului** [K][T]: o cheie a mașinii (făcută o dată) + o cheie a nodului (la fiecare logare), logarea printr-o adresă
  deschisă de om la furnizorul de identitate; legătura cu serverul: Noise IK (Curve25519, ChaCha20-Poly1305, BLAKE2s) după o
  schimbare de protocol din HTTP; serverul dă cheile publice ale celorlalți, adresele lor, regulile și releele. **Ce e înăuntru**
  (formatul cererilor, fluxul lung de „hartă”) **nu l-am găsit descris în documentații**, doar în codul lor → riscul principal:
  regula noastră („doar descrieri publice, nimic copiat sau tradus”) poate să nu lase loc aici.
- **Ocolirea routerului** [N][D]: STUN (aflăm adresa noastră văzută din afară), schimbul adreselor prin coordonare, trimiterea
  simultană din ambele părți, mesaje de probă; la NAT „greu” sau UDP blocat nu merge direct.
- **Releele de rezervă** [D]: legătură HTTPS spre releele rețelei, care duc pachete deja criptate; toate legăturile pornesc prin
  releu și apoi încearcă direct. **Avem:** clientul TLS 1.3 (o suită, X25519), TCP, DNS, DHCP. **Lipsește:** încadrarea releului.
- **Estimarea mea cinstită:** tunelul 2–3 sesiuni OS; ocolirea routerului 2–3; releul de rezervă 1–2; înscrierea + coordonarea
  3–5 (dacă se poate fără cod străin). **Total ~8–13 sesiuni OS**, plus probe pe aparat. Rămânem dependenți de serverul de coordonare.

## (2) Varianta 2 — OS-ul ascultă direct
- **Certificat adevărat** [A][L]: cont ACME cu pereche de chei, comandă, dovada domeniului, CSR, descărcare; cereri semnate JWS peste
  HTTPS. Dovada: http-01 doar pe portul 80, tls-alpn-01 pe 443, dns-01 printr-o înregistrare TXT (are sens doar cu API la furnizorul DNS).
- **Ce lipsește în OS (probabil):** serverul TLS (avem doar clientul), semnătura ECDSA (avem doar verificarea), CSR, JWS, serverul HTTP.
  ~4–6 sesiuni OS. **Adrian:** un nume de domeniu, o ușă deschisă în router, un nume care urmează adresa de acasă când se schimbă.
- **Dacă adresa de acasă e împărțită** [C]: furnizorii folosesc 100.64.0.0/10 între ei și client pentru NAT „de operator”; atunci
  nu ai ce deschide în router și varianta cade. Nu știu ce are Adrian. Workstation-ul ar sta cu fața la internet: cea mai mare deschidere.

## (3)–(4) Variantele 3 și 4
- **3. Releu de rezervă:** OS-ul încearcă releele pe rând (~1 sesiune OS); Adrian pune al doilea releu pe un aparat mereu pornit.
  Scapă de „un singur punct care cade”, nu de „al doilea aparat”. Nu deschide nimic nou spre afară.
- **4. Releul mutat pe un aparat mic, mereu în priză:** 0 sesiuni OS; Adrian cumpără/pregătește aparatul și mută releul (cu centrul).

| | de cine mai depindem | lucru (sesiuni OS) | ce face Adrian | ce se deschide spre afară |
|---|---|---|---|---|
| 1 | serverul de coordonare + releele lui | ~8–13 + probe | logarea o dată | nimic nou (legătură ieșită) |
| 2 | domeniu, DNS, ACME, router | ~4–6 | domeniu, router, poate DNS | workstation-ul, direct |
| 3 | al doilea aparat (oricare din două) | ~1 | al doilea releu | nimic nou |
| 4 | aparatul mic | 0 | cumpără, mută | nimic nou |

**Verdictul meu:** **acum 4** (apoi 3, cu laptopul ca rezervă): cel mai puțin lucru, nimic nou deschis, scapă de baterie.
**1 mai târziu**: frumoasă, dar mare și cu o parte nedescrisă public. **2 nu**: deschide workstation-ul și poate cădea la adresa împărțită.
**Ce nu știu:** dacă rețeaua lui Adrian e de felul celei din exemplu; dacă legătura de acasă are adresă publică; cât de stabile sunt
formatele de coordonare. Probă mică pe procesor: niciuna nu ajută aici; prima probă ar fi BLAKE2s + Noise IK pe vectorii publici.
