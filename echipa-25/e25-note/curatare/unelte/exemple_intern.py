"""Exemple INVENTATE de e25-note (nicio sursă, niciun text copiat; nu sunt date de antrenare și nici examen) pentru
măsurătoarea semnului `INTERN` (runda R8, pasul 4): replici de discuție despre treburile dinăuntrul unei enciclopedii
deschise (`INTERN`) și despre subiecte (`SUBIECT`), plus capcane (cuvintele de lucru folosite cu alt sens).
Rulare: python3 -I unelte/exemple_intern.py vectori/  → vectori/intern_exemple.jsonl"""
import json, os, sys

INTERN = [
    "Am propus pagina pentru ștergere, fiindcă nu are nicio sursă independentă și subiectul nu pare notabil. Ce ziceți?",
    "Cineva a revenit de trei ori la modificarea mea fără să explice. Pot cere protejarea paginii până se lămurește?",
    "Vezi [[Wikipedia:Notabilitate]] înainte să creezi articolul, altfel îl vor șterge repede.",
    "Formatul de cutie pentru localități nu mai afișează populația. A schimbat cineva ceva la el?",
    "Utilizatorul acela face vandalism de o săptămână; un administrator ar trebui să-l blocheze.",
    "Am mutat articolul la titlul corect și am lăsat o redirecționare de la cel vechi.",
    "Propun să unim cele două categorii, fiindcă au aproape aceleași articole. E nevoie de vot?",
    "{{Ștergere rapidă}} pagina e doar publicitate pentru o firmă, fără nimic enciclopedic.",
    "Mulțumesc pentru explicație! Acum înțeleg cum se pun referințele cu formatul de citare.",
    "Robotul tău adaugă legături interwiki greșite la paginile de dezambiguizare. Te rog să-l oprești.",
    "Am încărcat fotografia cu licență liberă, dar a fost marcată pentru ștergere de pe Commons.",
    "Nu sunt de acord cu ștergerea: există două cărți care tratează subiectul pe larg, le adaug diseară ca surse.",
    "Discuția de la Cafenea s-a încheiat fără consens, așa că rămâne cum era.",
    "Vezi și [[Utilizator:Exemplu/Cutie]] — acolo am pus o ciornă a articolului înainte să-l public.",
    "Ar fi bine să marcăm articolul ca ciot până adaugă cineva mai multe informații.",
    "Pagina de discuție a articolului e plină de certuri vechi; propun arhivarea ei.",
    "Am corectat diacriticele în titlurile categoriilor cu un robot, sunt cam două mii de pagini.",
    "Te rog semnează-ți mesajele cu patru tilde, ca să știm cine a scris.",
    "Neutralitatea articolului e discutabilă: secțiunea despre critici a fost scoasă de un singur editor.",
    "Special:Contribuții arată că același IP a modificat doar paginile despre echipa lui preferată.",
    "Am deschis o cerere de verificare a utilizatorilor, cred că sunt două conturi ale aceleiași persoane.",
    "Politica despre traduceri spune că trebuie menționată pagina sursă în rezumatul modificării.",
    "Poți să-mi spui cum adaug o imagine în cutia de informații? Am încercat și apare doar numele fișierului.",
    "Articolul a fost propus pentru calitate; mai lipsesc câteva referințe la secțiunea de istorie.",
    "Am reverificat legăturile externe moarte și le-am înlocuit cu arhive, unde se putea.",
    "Wikidata are altă dată de naștere decât articolul nostru; care e corectă?",
    "nu inteleg de ce mi s-a sters pagina, am scris despre trupa noastra si toate informatiile erau adevarate",
    "administratorii ar trebui sa raspunda mai repede la cererile de deblocare, astept de doua zile",
    "am pus format de sursa necesara la paragraful al doilea, nu are nicio referinta",
    "Vot: pentru promovarea articolului la articol de calitate. Bine scris și cu surse bune.",
    "WP:NPOV cere să prezentăm toate punctele de vedere importante, nu doar pe al nostru.",
    "Am creat Format:Cutie râu, dar parametrul pentru lungime nu se vede pe pagină.",
]
SUBIECT = [
    "După DOOM, forma corectă este Coreea de Sud, cu doi de e; varianta cu un singur e e greșită.",
    "Împăratul acela a domnit doar patru ani, dar a lăsat în urmă o reformă a monedei care a ținut un secol.",
    "Râul izvorăște din munții de la nord și se varsă în Dunăre după vreo trei sute de kilometri.",
    "Cred că anul bătăliei e greșit cu un an: cronicile vremii vorbesc de toamna lui 1475.",
    "Planta asta crește doar pe stâncile calcaroase și înflorește la începutul verii.",
    "Numele satului vine probabil de la un cuvânt vechi pentru fântână, nu de la numele unui boier.",
    "Ai dreptate, capitala a fost mutată abia după război, nu înainte.",
    "Mulțumesc! Nu știam că poezia a fost scrisă în exil; asta explică tonul ei trist.",
    "Mașina cu aburi a ajuns în țara noastră mai întâi la mori, abia apoi la căile ferate.",
    "Ce vrea să spună autorul prin „vremuri tulburi”? Mă gândesc la anii de după unire.",
    "Populația orașului a crescut mult în anii șaptezeci, când s-a construit combinatul.",
    "Teorema se poate demonstra și fără inducție, cu un desen simplu al triunghiurilor.",
    "Cuvântul acesta a intrat în română din turcă, prin negustori, nu direct din persană.",
    "Sunt două păreri despre locul nașterii lui: unii spun Iași, alții un sat de lângă.",
    "Lupul cenușiu trăiește în haită și vânează mai ales noaptea, iarna coborând spre sate.",
    "Fotbalul a ajuns la noi pe la 1900, adus de muncitorii străini de la fabrici.",
    "Biserica a fost ridicată din lemn, apoi refăcută din piatră după un incendiu.",
    "Nu cred că vulcanul mai e activ; ultima erupție știută e de acum câteva mii de ani.",
    "Pictorul a lucrat mult la Paris, dar tablourile lui cele mai cunoscute sunt cu peisaje de acasă.",
    "în ce an s-a deschis prima linie de tramvai din oraș? am auzit ca era trasă de cai",
    "Limba aceasta are șapte cazuri, dar în vorbirea de zi cu zi se folosesc mai puține.",
    "Rețeta veche se făcea cu untură, nu cu ulei, și se lăsa la cuptor toată noaptea.",
    "Cetatea a rezistat asediului trei luni, până când s-a terminat apa din fântâni.",
    "Telescopul acela a văzut primele imagini ale unei galaxii foarte îndepărtate.",
    "Compozitorul a scris opera în doar două luni, în timpul unei veri petrecute la munte.",
    "Mi se pare că explicația despre maree e prea scurtă; ar trebui spus și rolul Soarelui.",
    "Insula a fost locuită încă din epoca bronzului, după uneltele găsite acolo.",
    "Ai o carte bună despre istoria tiparului? Aș vrea să citesc mai mult despre primele tipărituri.",
    "Ciuperca aceasta e otrăvitoare și seamănă mult cu una comestibilă; trebuie mare atenție.",
    "Regula de acord e alta când subiectul e un nume colectiv, cum ar fi „majoritatea”.",
    "Deltele se formează unde râul aduce mai mult nămol decât poate duce marea.",
    "Mulțumesc pentru răspuns, acum înțeleg de ce se schimbă anotimpurile.",
]
CAPCANE = [   # SUBIECT, dar cu cuvinte de lucru folosite cu alt sens
    "Articolul 5 din Constituție spune că cetățenia se dobândește prin naștere sau prin cerere.",
    "La pagina 12 a cărții autorul descrie satul în care a copilărit.",
    "Administratorul blocului ne-a cerut să plătim întreținerea până la sfârșitul lunii.",
    "Legea prevede ștergerea datoriilor mai mici de o anumită sumă pentru cei cu venituri mici.",
    "Formatul hârtiei la tipăriturile vechi era mai mic decât cel de azi.",
    "Categoria de greutate a boxerului s-a schimbat după ce a slăbit zece kilograme.",
    "Sursa râului e într-o peșteră, de unde apa iese rece tot anul.",
    "Vandalismul asupra statuii din parc a fost condamnat de toată comunitatea.",
    "Blocarea drumului de către zăpadă a ținut satul izolat o săptămână.",
    "Cartea are o licență liberă, așa că poate fi copiată și împărțită oricui.",
    "Utilizatorul unui aparat auditiv trebuie să schimbe bateria la câteva zile.",
    "Notabilitatea unui scriitor în epocă se vedea după câte ediții avea o carte.",
    "Pagina aceea din istorie e una tristă: războiul a lăsat în urmă orașe pustii.",
    "Redirecționarea apei spre câmpuri s-a făcut prin canale săpate de mână.",
]

def main():
    rs = [{"id": f"intern{i}", "eticheta": "INTERN", "fel": "intern", "text": t} for i, t in enumerate(INTERN)]
    rs += [{"id": f"subiect{i}", "eticheta": "SUBIECT", "fel": "subiect", "text": t} for i, t in enumerate(SUBIECT)]
    rs += [{"id": f"capcana{i}", "eticheta": "SUBIECT", "fel": "capcana", "text": t} for i, t in enumerate(CAPCANE)]
    with open(os.path.join(sys.argv[1], "intern_exemple.jsonl"), "w", encoding="utf-8") as f:
        for r in rs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(len(rs), "exemple")

if __name__ == "__main__":
    main()
