# Simulări pe TUF: care idei de viteză și de învățare merită (Adrian, 5 dec 21:59)

Adrian: „să îl punem pe domnul laborator să facă simulări pe fiecare și să compare câștigurile; poate mai săpăm și căutăm alte idei; există benchmark-uri cu recorduri care explică cum au ajuns în top”.

## Ce se compară
**Învățare (același număr de pași / aceleași date — ce model învață mai mult):**
- L1 viteza de învățare „continuă”: constantă, scade doar la final (WSD), ca să se poată prelungi noapte de noapte
- L2 ghicește 2–4 cuvinte înainte (multi-token)
- L3 întâi texte scurte, apoi lungi
- L4 curățenia datelor (duplicate, texte slabe)
- L5 trucurile din cursa modded-nanogpt: a doua codificare a cuvintelor (value embeddings), legătura început–final (U-net), plafonarea numerelor mari (softcap), QK-norm
- **din recordurile 2026 (de verificat și ele):** fereastră de atenție care crește în timp, aliniere pe documente, mărimi diferite de lot, „smear”, poarta de atenție rară, scoaterea primului strat MLP

**Viteză (pe placa TUF, aceeași familie Ampere ca workstation-ul):**
- V1 calcul „2 din 4 pe zero” (rar structurat, nucleele tensor Ampere)
- V2 pasul înregistrat o dată (o singură lansare)
- V3 un singur program pe placă pentru tot pasul (megakernel / persistent)
- V4 datele fierbinți ținute în memoria rapidă de 4 MB (L2)

**Deja încercate în proiect — NU se reiau fără motiv nou:** Muon (S31, S99, S100), ReLU², ReBAR, lipirea operațiilor.

## Reguli
1. **Un model mic** (ex. 6 straturi, ~20–40 M parametri), aceleași date, același seed, aceeași durată; **martor** fără idee în fiecare comparație; ≥ 2 repetări — se raportează și zgomotul.
2. **Predicția scrisă ÎNAINTE de rulare** (cât ar trebui să câștige), apoi MĂSURAT vs prezis. Măsura de învățare: pierderea pe un set de validare ținut deoparte (bpb), nu pe datele de antrenare.
3. Placa TUF: paza termică 80 / 85 / 70 °C; nu încurcă panoul și QEMU-ul (OS-ul în QEMU rămâne pornit).
4. Uneltele de măsură pe Ubuntu (driver NVIDIA, PyTorch) sunt **doar pentru laborator**, nu intră în OS („fără raft” e pentru aplicațiile OS-ului). Dacă instalarea driverului cere ceva de la Adrian (Secure Boot / cheie MOK), întrebi în raport și treci la ideile pe procesor.
5. **Nimic în `kronos/`, examen, cyberspace sau cyber-gpu.** Rezultatele sunt doar propuneri: câștigătoarele trec la Kronos (L) / Cyber-GPU (V) cu „da”-ul lui Adrian, unde se re-măsoară pe workstation.
6. Codul străin (modded-nanogpt MIT, llm.c MIT, ThunderKittens MIT, FlashAttention BSD) doar citit pentru idei; scrii tu codul de probă.

## Unde cauți idei noi (benchmark-uri cu recorduri)
- modded-nanogpt (record 45 min → 40 s pe 8×H100, aug. 2026) — fiecare record are descrierea tehnicii: https://github.com/KellerJordan/modded-nanogpt
- graficul recordurilor: https://epoch.ai/data/nanogpt-speedrun-record-time
- ce a câștigat fiecare tehnică (estimări în secunde): https://www.lesswrong.com/posts/j3gp8tebQiFJqzBgg/how-the-nanogpt-speedrun-wr-dropped-by-20-in-3-months
- studiu pe o singură placă, model mic, eficiență pe date: https://arxiv.org/pdf/2606.22189
- llm.c (antrenare direct pe placă, fără biblioteci mari), ThunderKittens / lucrările „megakernel”

## Ce predai
`laborator-tuf/rezultate-simulari.md`: un tabel per idee — predicție, măsurat, zgomot, verdict (DA / OPȚIUNE / NU), cost de legare în Kronos / Cyber-GPU. Plus o listă „idei noi găsite” cu sursa.
