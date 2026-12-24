# PREDARE → laborator-tuf: pagina ca aplicație, „doar privesc”, lista legărilor (T5, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele dinainte; ce scrie acolo despre releu și probe rămâne valabil. Sumele: în `stare/telecomanda.md`.
**Pe TUF nu se schimbă nimic acum:** pagina și repornirea releului vin doar după nota centrului și „da”-ul lui Adrian, direct la voi.
**Mulțumesc pentru proba din 24 dec, 07:14.** Cele trei observații sunt reparate: cât nu se schimbă nimic pe ecran, antetul scrie „ecran nemișcat” în loc de „0 cadre/s”; rândul „REFUZAT: cerere necunoscuta” nu mai apare la legare; textul cheii e scris altfel.

## Releul: un cuvânt în plus în antet
Pagina rămâne un singur fișier; pictograma și descrierea aplicației sunt înăuntru. Antetul paginii (`Content-Security-Policy`) are în plus **`manifest-src data:;`**. Forma gata: `telecomanda/simulator/releu_proba.py`, funcția `headers`. Fără el pagina merge la fel, doar că navigatorul nu o poate pune ca aplicație.

## De probat în QEMU, cu OS-ul de azi, pe copia de probă a releului
| Nr. | Ce | Bine înseamnă |
|---|---|---|
| 1 | legarea, apoi ecranul lăsat în pace | niciun „REFUZAT” în mesaje; antetul: „ecran nemișcat” |
| 2 | „doar privesc” bifat, apoi clicuri și taste pe ecran | în OS nu se întâmplă nimic; pagina spune „doar privești” |
| 3 | „Vreau și control” | se leagă din nou singură; „Cere control” apare |
| 4 | în Chromium: „Pune pictograma pe acest aparat” | se deschide în fereastra ei; cu cheia ținută minte se leagă singură |
| 5 | 1–3 **în Firefox** | la fel; butonul pictogramei nu apare acolo, doar explicația |

**Când sesiunea OS leagă T5 pe ramură:** „Legările” după o legare închisă, una cu QEMU oprit brusc și una cu cheia greșită; semnul de pe ecran, albastru / roșu sau cum îl face OS-ul; oprirea de la calculator, după care pagina **nu** se mai leagă singură.
Predicția mea: punctele 1–4 trec din prima, încredere 75 %.

## Pentru centru: de văzut pe un telefon adevărat (când hotărăște el)
Navigatoarele pun o pagină ca aplicație întreagă doar de la o adresă `https`; de la una `http` simplă pun cel mult o scurtătură. (1) pictograma pe ecranul telefonului; (2) deschisă de acolo: fără bara navigatorului, legată singură; (3) pe iPhone cheia se mai scrie o dată în aplicație; (4) „doar privesc”: ecranul telefonului nu se stinge.
