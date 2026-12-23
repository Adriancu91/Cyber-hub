# V · Înmulțiri pe 4 biți la antrenare (Hadamard înainte, gradienți împărțiți înapoi)

**Ce e:** după 8 biți, următoarea treaptă: înmulțirile pe 4 biți, pe care placa noastră (familia Ampere) le are în hardware.
Înainte, o rotire Hadamard „împrăștie” valorile mari pe vecini, ca să încapă în 16 niveluri; înapoi, gradientul se desparte
în două bucăți de 4 biți și se aleg doar rândurile importante (cu corecție, ca media să rămână corectă).

**Sursa (deschisă):** Xi, Li, Chen, Zhu, „Training Transformers with 4-bit Integers”, 2023, https://arxiv.org/abs/2306.11987
**Câștigul raportat:** înmulțirea de până la ×2,2 față de f16; antrenarea întreagă cu până la 35,1 % mai rapidă (pe 8 × A100).
Din rezumatul tabelului lor (neverificat de mine în text): GPT-style până la +26,5 %, dar și **încetiniri de −25 %…−28 %** la unele
forme. Calitatea: la reglarea fină BERT, 0,7–2,4 puncte sub f16; la pre-antrenarea DeiT-Small, ~4 puncte sub f16; la traducere
~1 punct BLEU. **Nu au pre-antrenat niciun model de limbaj** (GPT apare doar la viteză).

**Ce cere de la motor:** program de înmulțire pe 4 biți (instrucțiunea pe 4 biți a plăcii prin compilatorul NAK: nedovedit că se
poate, ca și întrebarea B1 de la 8 biți); rotirea Hadamard pe blocuri; eșantionarea rândurilor înapoi; un oracol nou la Kronos.
**Cost:** mare (programe noi + oracol + probe de calitate). **Riscuri:** pierderea de calitate e deja la nivelul diferențelor pe care
le judecăm (0,01 bpb); pe text puțin și model mic, zgomotul eșantionării înapoi poate costa mai mult decât câștigă viteza.

**Proba mică pe procesor (dacă se reia vreodată):** pe activări reale salvate din Kronos (un lot), eroarea relativă a înmulțirii
pe 4 biți cu Hadamard față de f32 ≤ eroarea pasului nostru pe 8 biți × 2. Doar o socoteală, fără placă.

**Verdict: NU (acum)** — nicio dovadă pe pre-antrenare de limbaj, pierderi de calitate de 1–4 puncte, câștig doar la forme mari
și încetiniri raportate la forme mici ca a noastră. Pasul pe 8 biți e încă de lustruit (×1,25 azi). Rezultat negativ, notat ca să nu-l căutăm din nou.
