# PREDICTIE-3 — scrisă înainte de rularea testelor pe procesor (runda a treia, 23 dec 2026, 19:45)

Testele: `reparatii/teste/` (un program Rust fără dependențe; SIMULARE pe procesor, logica izolată, nu nucleul).

- **Z9-1 / Z9-2** (modelul discului FAT, tăiere la fiecare scriere de sector):
  - codul de azi, disc care scrie în ordine: **4** tăieri fără nicio versiune bună (ca în runda a doua; aici fiecare
    redenumire are 3 scrieri, deci aștept 4–6);
  - codul de azi, disc cu cache volatil: **mai mult de jumătate** din stări rele;
  - doar Z9-1, disc în ordine: **0**; doar Z9-1, cache volatil: tot **> 0**;
  - Z9-1 + Z9-2, ambele discuri: **0**.
- **Z4-1** (un octet stricat la scrierea fișierului nou): azi punctul vechi **pierdut**; cu reparația punctul vechi **întreg**.
- **Z5-1** (rulare tăiată după 2 puncte de control): azi **0** rânduri pe disc; cu reparația rândurile până la al doilea punct.
- **Z5-2** (o singură scriere refuzată): azi `REZULTAT` **lipsește** din raport; cu reparația **e acolo**.
- **Z4-2** (disc cu loc pentru un singur punct): azi rularea **pornește**; cu reparația **refuzată** înainte de primul pas.
- **Z7-3** (memorie mai mică decât tamponul): azi programul **se oprește brusc** (ca panica); cu reparația **eroarea obișnuită**.

Pragul: un test trece doar dacă pică pe codul de azi ȘI trece cu reparația. Pragurile nu se schimbă după rulare.
