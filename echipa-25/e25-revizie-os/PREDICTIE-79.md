# Predicția 79 — trecerea 81 (scrisă înainte de citirea codului, 2026-12-31 20:12)

Văzute înainte: mesajele commiturilor `0a294a80..1ab367a1` (P6-730, P6-731, os-960) și `git show --stat` (P6-730: `telecomanda/codec/src/encode.rs` +35 / −7, un test nou în `dus_intors.rs`, exemplul `masura.rs`; P6-731: `kernel/src/main.rs` +7 / −1, doar testul `kronos-fereastra`; os-960: un rând în `docs/RELEASES_PASTRATE.md`). Noaptea 1 rulează (centrul, 20:07: rândul 7 din 9); raportul ei nu e încă în hub.

1. P6-730 face RO80-1 cum l-am propus (căutarea derulării și după mutări, pe bucățile rămase, cu tot cu `MAX_MOVES`). Cred: da (80 %).
2. P6-730: găsesc un caz în care poza de la distanță iese greșită (o derulare care citește din locul pe care tocmai l-a scris o mutare, sau ordinea mutare → derulare la decodor alta decât la codor). Cred: nu (70 %); dacă da, „probabil”.
3. P6-731 schimbă doar un test (cod care rulează doar sub QEMU, după un cuvânt de test), nimic pe drumul plăcii. Cred: da, sigur (90 %).
4. Niciunul din cele trei nu atinge placa, `/disk/antrenare`, lista automată sau codul nopții care rulează (`cc24ac5` e pe stick). Cred: da (95 %).
5. Constatări noi de pierdere de date: 0 (90 %).
6. Raportul nopții 1: încă nu e în hub la ora citirii (85 %).
