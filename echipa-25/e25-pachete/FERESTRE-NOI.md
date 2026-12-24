# FERESTRE-NOI — a doua noapte pe ferestre noi (runda a noua, partea 3; doar nota, hotărârea e a lui Kronos)

**De ce:** `echipa-25/e25-revizie-motor/DRUMUL-NOPTII.md` F1: o rulare nouă pornește mereu de la fereastra 0 a pachetului,
iar A a folosit același `ferestre.bin` ca K-C1 (`db77b0f5…`): aceleași ~2,81 milioane de ferestre, în aceeași ordine.

## Ce parametru al pachetului mută ferestrele (din cod; FORMAT.md §3 și §13)
Pachetul S219 / S224 se face în doi pași, fiecare cu sămânța lui:
1. `pachet_os.py --samanta S` (azi **1163**): un singur generator `torch.Generator("cpu").manual_seed(S)` trage toate
   începuturile (pe grupe, după ponderile amestecului). **Altă `--samanta` = altă listă întreagă de ferestre**, cu
   aceleași proporții pe grupe și aceiași pași.
2. `pachet_os_amestec.py pachet --samanta S2` (azi **2219**): `random.Random(S2)` alege care 10 % din ferestre trec la
   conversație și unde încep acolo. **Altă `S2` = altă felie de conversație**.
Ca a doua noapte să fie pe ferestre noi, se schimbă **amândouă** (de ex. 1164 și 2220); restul rețetei rămâne la fel. Ambii
pași se fac azi și fără Python (crate-ul, `tests/aur.rs` și `tests/pachet_intreg.rs`: identic la octet cu uneltele).
Altă cale, fără pachet nou: OS-ul să înceapă de la fereastra la care s-a oprit noaptea trecută (2.812.896); dar pachetul de
azi mai are doar 1.267.104 ferestre după ea (~31 % dintr-o noapte), deci ar trebui oricum un pachet cu mai mulți pași. Asta
e o schimbare în OS, nu în pachet.

## Cum se verifică (măsurat pe procesor, `tests/ferestre_noi.rs`, scara 1/100 a unei nopți A, tragere uniformă)
- Aceeași sămânță → lista identică (asta e F1). Sămânță nouă → **0** ferestre la același indice cu același început.
- Textul acoperit: o noapte acoperă ~66 % din șir (2,81 M × 516 / 1,34 G ≈ 1,07 treceri; teoria 1 − e^−1,07 = 0,661;
  măsurat 0,663), iar **două nopți cu semințe diferite acoperă amândouă ~44 %** (teoria 0,437; măsurat 0,439). Cu aceeași
  sămânță: 66 % „de două ori”, în aceeași ordine. Deci sămânța nouă nu dă text nou (șirul e același), ci altă ordine și
  alte tăieturi ale ferestrelor; text nou dă doar un șir mai mare (de ex. `WIKI-NOU.md`).
- Pe pachetul adevărat se verifică la fel: `Ferestre::citeste` (`kfe1.rs`) pe cele două `ferestre.bin`, numărul de indici cu același
  început (trebuie ~0) și numărul de ferestre pe grupă (trebuie să fie apropiat, aceleași ponderi). Pe tragerea pe grupe
  grupele mici (de ex. numerele) se repetă mai des; cifrele de mai sus sunt pentru tragerea uniformă.
