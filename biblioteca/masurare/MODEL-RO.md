# Un model românesc mic, doar pentru măsurare (nota centrului, 28 dec 2026, 15:00; Adrian 14:57, „Da … 3”)

Scris de sesiunea `biblioteca`, tura a treizeci și șaptea, 28 dec 2026, 16:55. **Nimic descărcat** (doar fișele și lista
fișierelor de pe Hugging Face, plus depozitul de cod RoGPT2 clonat pentru citire, în afara hub-ului, fără să rulez nimic).
Modelul ar fi folosit doar ca măsură (de ex. cât de „firesc” e un text românesc), niciodată ca profesor, nucleu sau
evaluator al lui Kronos și niciodată ca sursă de text (legea lui Kronos, `DECIZII.md`).

## 1. RoGPT2-base (`readerbench/RoGPT2-base`) — licența greutăților NU e scrisă nicăieri
- **Fișa modelului pe Hugging Face** (citită azi): în antet doar `language: ro`; câmpul de licență lipsește, iar textul fișei
  nu numește nicio licență. În depozit: `README.md`, `config.json`, `merges.txt`, `vocab.json`, `pytorch_model.bin`
  (510.404.191 o.), `tf_model.h5` (497.933.648 o.) ș.a. — **niciun fișier `LICENSE`** (MĂSURAT: lista fișierelor).
- **Depozitul de cod** `github.com/readerbench/RoGPT2` (clonat azi, commit `f06acd82…`, 19 oct 2022): are un fișier
  `LICENSE` = textul obișnuit **Apache-2.0**, cu rândul de drepturi necompletat („Copyright [yyyy] [name of copyright
  owner]”; SHA-256 `c71d239d…0ab4`). README-ul nu scrie nicio licență și **nu spune că ea acoperă greutățile**; greutățile
  nu sunt în acest depozit (README-ul trimite la Hugging Face și la un dosar Nextcloud al autorilor).
- **Lucrarea:** Niculescu, Ruseti, Dascălu, „RoGPT2: Romanian GPT2 for Text Generation”, IEEE ICTAI 2021, pp. 1154–1161
  (citarea din README). N-am citit-o (e la IEEE); README-ul și fișa nu trimit la vreo licență în ea.
- **Concluzia mea:** licența Apache-2.0 e scrisă doar pentru **codul** din depozitul GitHub; pentru **greutăți** nu există o
  licență scrisă limpede. Se poate presupune că autorii voiau aceeași licență, dar presupunerea nu e regula noastră.
  → **RoGPT2-base nu trece** (ca la FuLG: ce nu e scris limpede nu se ia).

## 2. Propunerea: GPT-Neo Romanian 125M (`iliemihai/gpt-neo-romanian-125m`)
- **Licența:** câmpul de licență al fișei = **MIT** (`license: mit` în antetul `README.md`, scris de autori; citit azi).
  Nu are fișier `LICENSE` separat; MIT cere doar păstrarea notei de drepturi și a textului licenței lângă copie.
- **Autori:** Ștefan Dumitrescu și Mihai Ilie (scris în fișă). Fișa nu are încă evaluări.
- **Mărimea:** GPT-Neo, 12 straturi, lățimea 768, 12 capete, fereastra 2.048, vocabular 64.000 (MĂSURAT în `config.json`)
  → ~125 mil. de greutăți după nume (SOCOTIT: ~85 mil. în straturi + ~49 mil. în tabelul de cuvinte ≈ 134 mil.) — sub
  plafonul de ~150 mil. Fișierul PyTorch: 593.402.733 o. (MĂSURAT în lista fișierelor; mai sunt `flax_model.msgpack`
  543 MB și `opt_state.msgpack` 1,63 GB, care **nu trebuie** aduse).
- **Pe ce a învățat** (scris în fișă): ~40 GB de text românesc curățat, „Oscar, Opus, Wikipedia, literatură” ș.a. — nu
  contează pentru măsurare, dar înseamnă că **a văzut Wikipedia RO**: un text de pe rafturile noastre îi va părea mai
  „cunoscut” decât unul nou. Kronos trebuie să țină cont la orice comparație.
- **Mai mare, tot MIT:** `dumitrescustefan/gpt-neo-romanian-780m` (MIT în fișă) — peste plafon, doar dacă se cere.
- **De citit înainte de aducere:** fișa din nou, în ziua aducerii (licența se poate schimba), și suma fișierului.

## 3. Ce cer
- **PREDARE → kronos:** RoGPT2-base fără licență scrisă pentru greutăți (§1); în locul lui, GPT-Neo Romanian 125M, MIT
  (§2), doar `pytorch_model.bin` + fișierele de cuvinte (~0,6 GB).
- **PREDARE → centru:** aducerea (~0,6 GB, sub 1 GB) e a Laboratorului sau a lui Kronos, după „da”-ul centrului; eu nu
  descarc nimic.
