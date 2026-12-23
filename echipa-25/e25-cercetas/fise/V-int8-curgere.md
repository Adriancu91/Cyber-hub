# V · Datele rămân pe 8 biți și *între* operații („curgerea pe 8 biți”, Jetfire)

**Ce e:** azi pasul pe 8 biți înmulțește pe 8 biți, dar între operații datele se scriu în memoria plăcii pe 16/32 biți.
Ideea: activările, greutățile și gradienții circulă prin memorie pe 8 biți, cu câte o scară pe fiecare pătrățel de 32 × 32;
fiecare operație citește 8 biți, calculează înăuntru mai precis și scrie tot 8 biți. Mai puține drumuri placă ↔ memorie.

**Sursa (deschisă):** Xi, Chen, Zhao, Zheng, Chen, Zhu, „Jetfire: Efficient and Accurate Transformer Pretraining with INT8
Data Flow and Per-Block Quantization”, 2024, https://arxiv.org/abs/2403.12422 (licență CC BY 4.0).
**Câștigul raportat:** un bloc transformer întreg ×1,42 și memorie ×1,49 mai puțină, la lățimea 4.096; operațiile: înmulțiri ×1,4,
cele de memorie (normarea, GELU) ×1,8, pe RTX 4090. Din tabelul lor (citit doar din rezumatul paginii, de verificat): lățimea 2.048
×1,37, lățimea **1.024 doar ×1,07**. Calitatea: pre-antrenare GPT-2 124M–774M „comparabilă” cu f16 (atenția rămâne pe 16 biți).
**La noi:** lățimea e 768, sub cea mai mică din tabel → mă aștept la **≤ 5 % pe pas** (DEDUS, nu măsurat). Câștigul crește cu lățimea:
contează abia la un Kronos lat, nu la 12/16 × 768.

**Ce cere de la motor:** formatul „8 biți + scară pe pătrățel” peste tot; rescrierea normării, GELU, adunării reziduale și a
erorii să citească/scrie așa; înmulțirea înapoi pe gradienți pe 8 biți (azi nedovedită la noi). Practic, tot pasul rescris.
**Cost:** mare: 6–10 sesiuni Cyber-GPU + oracolul Q la Kronos. **Riscuri:** calitatea pe română nedovedită; gradienții pe 8 biți
pot strica antrenările lungi (lucrarea are cel mult 120.000 de pași); ciocnire cu atenția noastră (rămâne pe 16 biți).
Bonus pentru tema M: activările ținute pe 8 biți ar elibera memorie (×1,49 la ei).

**Proba mică pe procesor (propusă):** în oracolul pe procesor, 2 straturi × 768, 200 de pași, aceleași date și sămânță: varianta în
care activările salvate pentru înapoi trec prin „8 biți + scară 32 × 32” (rotunjire și înapoi), față de f32.
**Prag:** pierderea la pasul 200 diferă ≤ 0,01 și octeții scriși/citiți între operații (numărați) scad ≥ 35 %. Altfel: nu.

**Verdict: MAI TÂRZIU** — mecanismul e bun și se potrivește cu „mai puține drumuri prin memorie”, dar la lățimea 768 câștigul
raportat e mic, iar costul e o rescriere a pasului. Revine când lățimea trece de ~1.536 sau dacă tema M are nevoie de activări mici.
