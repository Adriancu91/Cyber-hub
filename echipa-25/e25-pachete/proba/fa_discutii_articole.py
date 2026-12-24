"""Face arhiva mică de probă pentru `discutii --spatiu 1` (runda a șaisprezecea): pagini de discuție INVENTATE de noi
(nume, semnături, texte), câte un fir pe fiecare regulă din `biblioteca/retete/discutii-articole/RETETA.md` §3.
Folosire: python3 -I fa_discutii_articole.py <dosar>  → <dosar>/mica.xml.bz2 (doar biblioteca standard)."""
import bz2, sys, os
from xml.sax.saxutils import escape

SA = "[[Utilizator:Ana Test|Ana Test]] ([[Discuție utilizator:Ana Test|discuție]]) 3 martie 2019 10:00 (EET)"
SB = "--[[Utilizator:Bogdan Proba|Bogdan]] 3 martie 2019 12:30 (EET)"
SC = "[[Utilizator:Corina Exemplu|Corina]] 4 martie 2020 09:15 (EET)"
SR = "[[Utilizator:ArhivaBot|ArhivaBot]] 5 martie 2020 01:00 (EET)"
LUNG = ("Râul are cam patruzeci de kilometri, după harta veche din atlasul școlar, dar măsurătorile noi dau o lungime "
        "ceva mai mică, fiindcă albia a fost îndreptată în mai multe locuri.")

def discutie():
    return "\n".join([
        "{{Proiect Geografie|clasă=ciot}}",
        "Articolul a fost tradus din altă limbă.",
        "== Lungimea râului ==",
        "Cât de lung e de fapt râul? În articol scrie altceva decât în cartea mea. " + SA,
        ":" + LUNG + " " + SB,
        "::Mulțumesc, Bogdan Proba! Atunci schimb cifra. " + SA,
        "== Contact ==",
        "Am fotografii cu râul, scrie-mi la ana.test@exemplu.ro dacă le vrei pentru articol. " + SA,
        ":" + LUNG + " " + SB,
        "== Telefon ==",
        "Pentru poze sunați la 0722 123 456 oricând, sunt de la muzeul satului. " + SC,
        ":" + LUNG + " " + SB,
        "== Adresa ==",
        "Le găsiți la muzeu, pe str. Florilor nr. 5, la etajul întâi. " + SC,
        ":" + LUNG + " " + SB,
        "== Arhivare ==",
        "Se poate muta discuția veche în arhivă? E foarte lungă pagina. " + SA,
        ":Am mutat discuțiile mai vechi de un an în arhivă. " + SR,
        ":" + LUNG + " " + SB,
        "== Doar șablon ==",
        "Am corectat legătura spre harta râului, se vede acum bine? " + SC,
        ":{{rezolvat}} " + SB,
        "::Ok, mersi. " + SC,
        "== Monolog ==",
        "Notez aici ce surse am folosit pentru secțiunea despre afluenți. " + SA,
        ":" + LUNG + " " + SA,
        "== Scurt ==",
        "E bine scris numele satului de la izvor? " + SA,
        ":Da, e scris bine, l-am verificat în dicționarul localităților. " + SB,
    ])

def pagina(titlu, ns, id_, text, redirect=None):
    r = f'    <redirect title="{escape(redirect)}" />\n' if redirect else ""
    return (f"  <page>\n    <title>{escape(titlu)}</title>\n    <ns>{ns}</ns>\n    <id>{id_}</id>\n{r}"
            f"    <revision>\n      <id>{id_}0</id>\n      <text bytes=\"{len(text.encode())}\" xml:space=\"preserve\">"
            f"{escape(text)}</text>\n    </revision>\n  </page>\n")

viu = "== Data nașterii ==\nE corectă data nașterii? " + SA + "\n:" + LUNG + " " + SB
x = ('<mediawiki xmlns="http://www.mediawiki.org/xml/export-0.11/" version="0.11" xml:lang="ro">\n'
     '  <siteinfo><sitename>Proba</sitename></siteinfo>\n'
     + pagina("Râul Inventat", 0, 1, "Râul Inventat este un râu. [[Categorie:Râuri]]")
     + pagina("Discuție:Râul Inventat", 1, 101, discutie())
     + pagina("Discuție:Ion Viu", 1, 102, viu)
     + pagina("Discuție:Râul Vechi", 1, 103, "#REDIRECTEAZA [[Discuție:Râul Inventat]]", "Discuție:Râul Inventat")
     + pagina("Wikipedia:Oracol", 4, 104, viu)
     + "</mediawiki>\n")
os.makedirs(sys.argv[1], exist_ok=True)
open(os.path.join(sys.argv[1], "mica.xml.bz2"), "wb").write(bz2.compress(x.encode(), 9))
