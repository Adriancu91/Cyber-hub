# Fila Kronos din panoul de pe TUF — încercată azi, 28 dec 2026 17:21 (M-77, C-215)

## 1. Merge azi de pe telefon? **Da**
- Panoul rulează pe TUF și răspunde și pe adresa Tailscale a laptopului (HTTP 200 la 17:22). Pe telefon se deschide cu aplicația Tailscale pornită, ca înainte.
- Am pus o întrebare din fila Kronos la 17:21:55 („Ce este un atom?”). **Răspunsul a venit în 3,4 s.**
  - Modelul e **#513 `kronos_513_q8_0.kgr`** (110.859.008 o., cel de pe stickul QEMU din 5 dec).
  - Rulează în OS-ul din QEMU, pe procesor, cu 48 de simboluri pe răspuns.
- **Ce pică:**
  - **Răspunsurile n-au sens.** E modelul mic și vechi: „Un atom este un atom de la un asteroid.”
  - **OS-ul din QEMU e vechi.** E ISO-ul din 5 dec (`cyber-gpu 408c69c`), nu cel de azi.
  - **Două carduri ale panoului au „Temporary failure in name resolution”:** agentul de bord al workstation-ului (date de acum ~13 h) și `live/kronos.json` (de acum 7 zile). Numele nu se rezolvă din panou la citire. Push-urile din terminal merg, deci pare de la panou: e de verificat; n-am atins nimic.
- Captura (ecran de telefon, 412 px lățime, fără nimic personal): `fila-kronos-telefon-20261228.png`.

## 2. Ca fila să folosească modelul nopții 2 (`model_513_pas_117064.kgr`)
Fișierul are 392.361.952 o. (f32), SHA-256 `2e4ee35e…6f82`. Încape pe stickul QEMU (960 MB liberi).

**Pasul lui Adrian:** trimite fișierul de pe stickul stației pe TUF cu Taildrop (Tailscale → „Send file” → TUF), cum s-a făcut cu #513 în decembrie. Atât.

**Pașii mei, după ce sosește:**
1. Verific suma (`2e4ee35e…`); altă sumă → nu-l folosesc.
2. Îl pun pe stickul QEMU (`os-qemu.sh model <fișier> <sumă>`).
3. Pun în QEMU un ISO nou: candidatul pe care îl alege centrul (de ex. `cand-857m`), ca OS-ul să citească formatul de azi.
4. Fila trebuie să ceară acest model (`run kronos --model /usb/kronos/model_513_pas_117064.kgr …`). Azi ia singur #513 dacă îl găsește, deci e o schimbare mică în `panou.py`, de făcut de sesiunea care ține panoul.
5. Încerc 3 întrebări și scriu aici timpul. Modelul e f32 și de ~3,5 ori mai mare, deci răspunsul va fi mai lent: SOCOTIT ~10–15 s, nemăsurat.

Nimic instalat în sistem. Bancul și aducerea feliei de copii merg mai departe.
