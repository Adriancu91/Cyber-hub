# De unde vine ce e în `cyber_media`

Aceleași reguli ca la motor (`navigator/CLAUDE.md` §3): scriem după standarde; alte decodoare (ffmpeg, libFLAC, …) nu au fost citite, niciun rând copiat sau tradus. `ffmpeg` e folosit doar ca **unealtă de probă** în cloud: face fișierele de test și spune ce eșantioane trebuie să iasă; nimic din el nu intră în cod sau în hub (afară de câteva fișiere de sunet mici făcute cu el, în `tests/date/`, care sunt date, nu cod).

| Data | Ce | Sursa | Licență | Ce am luat |
|---|---|---|---|---|
| 2026-12-25 | `src/flac.rs` | IETF RFC 9639, „Free Lossless Audio Codec (FLAC)” (decembrie 2024): `fLaC`, blocurile de metadate, STREAMINFO, antetul cadrului, numărul scris ca UTF-8, cele patru feluri de subcadre, predicția fixă și LPC, restul cu coduri Rice, canalele legate, CRC-8 și CRC-16; textul nu a fost deschis în sesiune (scris din cunoașterea formatului public) și verificat la bit cu ffmpeg pe 53 de fișiere | IETF Trust (RFC) | formatul și algoritmii |
| 2026-12-25 | `src/wav.rs` | formatul RIFF / WAVE public al Microsoft (WAVEFORMATEX, WAVEFORMATEXTENSIBLE), EBU Tech 3306 (RF64) | documentație publică | formatul |
| 2026-12-25 | `a_law`, `mu_law` în `src/wav.rs` | ITU-T G.711 (1988) | ITU-T, recomandare publică | regula de decodare |
| 2026-12-25 | MD5 în `tests/sunete.rs` (doar în teste) | IETF RFC 1321 | RFC | algoritmul; constantele se calculează din sinus |
| 2026-12-25 | testele | fișiere făcute cu ffmpeg (`tools/set_proba.sh`); din WPT (commit `77889c94`) doar rulate: `webcodecs/sfx*`, `media/speech.wav`, `webaudio/resources/*.wav` | BSD 3-clause (WPT) | doar rulate, nu copiate în hub |
