# Ideea lui Adrian: copierea greutăților cu comenzi puține, de la mici la mari, suprapuse cu lucrul plăcii

- **De la:** Adrian (3 dec 19:00, prin centrul de comandă) · **Pentru:** cyber-gpu (C-173 punctul 1b), cyber-universe
- **Stare:** de evaluat (analiză + predicție scrisă întâi; nimic pe placă fără rând martor)

## Ideea, în cuvintele lui
„Copierea greutăților ar trebui să fie mai puține comenzi, dar în mod diferit: începe cu comenzi mici, progresiv din ce în ce mai mari. Primele comenzi mici se transferă rapid și îi dau plăcii mai repede de lucru; celelalte, din ce în ce mai mari, se transferă în timp ce placa lucrează la primele — astfel placa nu așteaptă.”

## Ce știm deja (centrul, din măsurători)
- Greutățile stau deja în memoria plăcii; „copierea” e placa însăși care le rearanjează pe 8 biți. Comenzile pasului se trimit dinainte, ca pachet (2 trimiteri pe pas, P6-324); golul dintre lansări ≤ ~4,5 µs. Deci așteptarea după transfer, în forma literală, e deja aproape zero (plafon ≤ 3,7 ms pe tot pasul).
- Lecția `q8_rows_cm` (os-566, +1,9 ms): mai puține comenzi cu bucăți MARI = placa stă pe jumătate goală.

## Ce merită verificat din idee (întrebări pentru Cyber-GPU)
1. **Suprapunerea:** copiile pe 8 biți ale stratului k sunt necesare abia la înmulțirile stratului k din pasul următor. Se pot face „în timp ce placa lucrează la altceva” (lipite în aceeași lansare cu alt calcul care nu umple placa, sau în lansări care rulează în paralel)? Ce câștig prezis?
2. **Ordinea și mărimea bucăților:** în planul 1b (3 lansări prin tabel), contează ordinea matricilor (mici întâi) sau mărimea blocurilor pentru cât de plină e placa la începutul și sfârșitul lansării? O măsurătoare ieftină: aceeași lansare cu tabelul ordonat mic→mare vs mare→mic.
3. Dacă răspunsul e „nu aduce nimic”, scrieți de ce, în două rânduri pe înțelesul lui Adrian.
