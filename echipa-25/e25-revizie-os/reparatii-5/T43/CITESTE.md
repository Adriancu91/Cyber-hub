# T43 — rândul cheii G în refuzul pazei, după P6-640 (R42-2)

Doar un model pe procesor (`model_t43.py`, Python 3, fără biblioteci), scris de noi după citirea codului:
OS `ecb937d6` `gpu_i14.rs` r. 18635–18648 și Cyber-GPU `367721c` `nefinit.rs` r. 821–878 (`grow_key`, `resumed_with_grow`, `grow_key_line`).
Partea `resumed()` (scara, pașii buni, refacerile) e un singur „da / nu”: „alt motiv de refuz”.

**Întrebarea:** în mesajul de refuz al cheilor pazei, rândul `garda_creste: punct …, rand …` apare exact când cheia G e un motiv al refuzului?
**Ieșirea** (`IESIRE.txt`): 94 de refuzuri modelate; înainte de P6-640, în 14 apare `… : DA` lângă un refuz din alt motiv; după P6-640, 0. TRECE.
**Ce nu schimbă P6-640:** nimic în afară de textul refuzului; nicio scriere, nicio altă hotărâre.
**Proba în QEMU (a sesiunii OS, dacă vrea):** un punct cu `garda_buni` ≥ G sub plafon și același G → refuzul fără rândul `garda_creste`; același punct cu alt G → refuzul cu `… : NU`.
