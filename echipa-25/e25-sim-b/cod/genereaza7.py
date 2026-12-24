# e25-sim-b, SIM-7: lumea fictivă a probei D a cercetașului (copiată de la echipa-25/e25-cercetas/proba-d/genereaza.py,
# la cererea centrului), cu un singur adaos la capăt: încă 200 de oameni „de reglaj” (sămânța 2027), făcuți DUPĂ lumea
# veche, ca primii 2.000 să rămână la bit aceiași. Pe ei se aleg parametrii memoriei (k, τ, λ), nu pe cei 1.000 de probă.
#   python3 genereaza7.py --iesire /home/claude/sim7-date
# --- de aici în jos, codul cercetașului (cu adaosul marcat „SIM-7”) ---
# e25-cercetas, proba D: lumea fictivă (SIMULARE). Scris de noi, de la zero.
# 2.000 de persoane inventate × 6 atribute, biografii din șabloane scrise de noi, întrebări cu răspuns.
# Datele sunt DOAR pentru simulare: nu intră în niciun set de date al lui Kronos.
#   python3 genereaza.py --iesire /home/claude/proba-d-date   (sămânța lumii e fixă: 2026)
# Ideea probei (nu codul): Allen-Zhu & Li 2023, arXiv 2309.14316 (vezi PROVENIENTA.md).
import argparse, json, os, random

p = argparse.ArgumentParser()
p.add_argument("--iesire", default="/home/claude/sim7-date")
p.add_argument("--reglaj", type=int, default=200)
p.add_argument("--persoane", type=int, default=2000)
p.add_argument("--formulari", type=int, default=5)
a = p.parse_args()
R = random.Random(2026)

BARBATI = ("Andrei Mihai Ion Gheorghe Vasile Alexandru Adrian Bogdan Cristian Dan Dorin Florin Gabriel Horia "
           "Iulian Lucian Marius Matei Nicolae Ovidiu Paul Radu Sorin Ștefan Teodor Tudor Valentin Victor "
           "Viorel Costin Emil Eugen Laurențiu Liviu Mircea Octavian Petru Răzvan Sergiu Traian").split()
FEMEI = ("Ana Maria Elena Ioana Andreea Alina Bianca Camelia Carmen Cristina Daniela Diana Doina Gabriela "
         "Irina Iulia Larisa Laura Lavinia Lucia Magda Mihaela Mirela Monica Natalia Oana Raluca Roxana "
         "Simona Sorina Teodora Valentina Vera Viorica Adina Corina Delia Flavia Ilinca Rodica").split()
NUME = ("Popescu Ionescu Popa Dumitru Stoica Stan Gheorghiu Rusu Munteanu Matei Constantin Șerban Moldovan "
        "Lazăr Ciobanu Florea Ilie Dobre Barbu Nistor Toma Mocanu Oprea Dinu Ene Tudose Marin Sandu Neagu "
        "Cozma Bălan Pavel Voicu Manea Zamfir Coman Iordache Petcu Avram Badea Cristea Lungu Vlad Mitrea "
        "Răducanu Preda Albu Căpraru Drăgan Ursu Bucur Ardeleanu Croitoru Grigore Husar Jitaru Lupu Mazilu "
        "Nedelcu Olaru Paraschiv Rotaru Sârbu Tănase Vasilescu Zaharia Anghel Bratu Chiriac Dragomir Enache "
        "Filip Ghiță Hodoroabă Istrate Leca Mihăilă Negru Pârvu Roman Stanciu").split()
ORASE = ("București Cluj-Napoca Iași Timișoara Constanța Craiova Brașov Galați Ploiești Oradea Brăila Arad "
         "Pitești Sibiu Bacău Târgu Mureș Baia Mare Buzău Botoșani Satu Mare Râmnicu Vâlcea Suceava "
         "Piatra Neamț Drobeta-Turnu Severin Târgu Jiu Tulcea Focșani Bistrița Reșița Alba Iulia Giurgiu "
         "Deva Hunedoara Zalău Sfântu Gheorghe Bârlad Vaslui Roman Turda Mediaș Slobozia Alexandria "
         "Călărași Miercurea Ciuc Slatina Târgoviște Câmpina Lugoj Onești").split(" ")
# orașele cu două cuvinte: le refacem din lista de mai sus
ORASE = [o for o in " ".join(ORASE).replace("Târgu Mureș", "Târgu_Mureș").replace("Baia Mare", "Baia_Mare")
         .replace("Satu Mare", "Satu_Mare").replace("Râmnicu Vâlcea", "Râmnicu_Vâlcea")
         .replace("Piatra Neamț", "Piatra_Neamț").replace("Târgu Jiu", "Târgu_Jiu").replace("Alba Iulia", "Alba_Iulia")
         .replace("Sfântu Gheorghe", "Sfântu_Gheorghe").replace("Miercurea Ciuc", "Miercurea_Ciuc").split()]
ORASE = [o.replace("_", " ") for o in ORASE]
SPECIALIZARI = ("informatică;drept;medicină;istorie;geografie;matematică;fizică;chimie;biologie;filologie;"
                "economie;contabilitate;arhitectură;sociologie;psihologie;filosofie;teologie;agronomie;"
                "silvicultură;construcții;electronică;automatică;mecanică;energetică;farmacie;"
                "medicină veterinară;jurnalism;muzică;arte plastice;educație fizică;limbi străine;"
                "științe politice;relații internaționale;geologie;ecologie;statistică;marketing;"
                "management;turism;urbanism").split(";")
TIPURI_U = ["Universitatea din", "Universitatea Tehnică din", "Institutul Politehnic din",
            "Academia de Studii din", "Universitatea de Științe din", "Colegiul Universitar din"]
UNIVERSITATI = sorted({f"{R.choice(TIPURI_U)} {R.choice(ORASE)}" for _ in range(80)})[:45]
SILABE = "ra ve lo mi da no ta si ce bu ro ga li te zo pa ne vi co lu ma re to fi".split()
SUFIX = ["Soft", "Construct", "Agro", "Trans", "Med", "Grup", "Industrial", "Logistic", "Design", "Energie"]
FIRME = {}
while len(FIRME) < 120:
    n = "".join(R.choice(SILABE) for _ in range(R.choice([2, 3]))).capitalize()
    FIRME[f"{n} {R.choice(SUFIX)}"] = R.choice(ORASE)   # fiecare firmă are un singur oraș (ca în lucrare)
FIRME_L = sorted(FIRME)
LUNI = "ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie".split()

# Cinci formulări pe atribut, scrise de noi. {N} = numele întreg (în fiecare propoziție, ca ordinea să se poată
# amesteca fără pronume), {a} = „ă” la femei. (Pe brațul (a) fiecare om are o singură formulare, aleasă o dată.)
SAB = {
 "data": ["{N} s-a născut pe {X}.", "{N} a venit pe lume pe {X}.", "{N} este născut{a} pe {X}.",
          "Pe {X} s-a născut {N}.", "{N} și-a început viața pe {X}."],
 "oras": ["{N} s-a născut în orașul {X}.", "{N} este originar{a} din {X}.", "{N} are ca oraș natal {X}.",
          "{N} și-a petrecut copilăria în {X}, orașul în care s-a născut.", "Locul nașterii pentru {N} este {X}."],
 "univ": ["{N} a studiat la {X}.", "{N} a absolvit {X}.", "{N} a urmat cursurile de la {X}.",
          "La {X} a învățat {N}.", "{N} și-a făcut studiile la {X}."],
 "spec": ["{N} s-a pregătit în domeniul {X}.", "{N} s-a specializat în {X}.", "Domeniul ales de {N} a fost {X}.",
          "{N} are o diplomă în {X}.", "{N} a urmat specializarea {X}."],
 "firma": ["{N} lucrează la {X}.", "{N} este angajat{a} la {X}.", "{N} își câștigă existența la {X}.",
           "{N} are un post la {X}.", "De câțiva ani, {N} lucrează pentru {X}."],
 "oras_f": ["{N} lucrează în {X}.", "{N} merge la serviciu în {X}.", "{N} are biroul în {X}.",
            "{N} s-a mutat în {X} pentru serviciu.", "Firma la care lucrează {N} se află în {X}."],
}
INTREBARI = {"data": "Când s-a născut {N}?", "oras": "În ce oraș s-a născut {N}?",
             "univ": "La ce universitate a studiat {N}?", "spec": "Ce specializare a urmat {N}?",
             "firma": "La ce firmă lucrează {N}?", "oras_f": "În ce oraș lucrează {N}?"}
ATR = list(SAB)

nume_folosite, oameni = set(), []
while len(oameni) < a.persoane:
    fem = R.random() < 0.5
    n = f"{R.choice(FEMEI if fem else BARBATI)} {R.choice(NUME)}"
    if n in nume_folosite:
        continue
    nume_folosite.add(n)
    firma = R.choice(FIRME_L)
    oameni.append({"nume": n, "fem": fem,
                   "data": f"{R.randint(1, 28)} {R.choice(LUNI)} {R.randint(1950, 2005)}",
                   "oras": R.choice(ORASE), "univ": R.choice(UNIVERSITATI), "spec": R.choice(SPECIALIZARI),
                   "firma": firma, "oras_f": FIRME[firma]})


def propozitie(om, atr, k):
    return SAB[atr][k].format(N=om["nume"], X=om[atr], a="ă" if om["fem"] else "")


def biografie(om, amesteca):
    ordine = ATR[:]
    if amesteca:
        R.shuffle(ordine)
    return " ".join(propozitie(om, t, R.randrange(5)) for t in ordine)


# (a) o singură biografie pe om: formulări alese o dată, ordinea fixă
bio1 = [biografie(om, False) for om in oameni]
# (b) cinci biografii pe om, fiecare cu formulări alese din nou și ordinea propozițiilor amestecată
bio5 = [[biografie(om, True) for _ in range(a.formulari)] for om in oameni]
qa = [[{"q": INTREBARI[t].format(N=om["nume"]) + " Răspuns:", "r": " " + om[t], "atr": t} for t in ATR]
      for om in oameni]
# --- SIM-7: oamenii de reglaj, cu altă sămânță, după lumea veche (care rămâne neatinsă) ---
n_vechi = len(oameni)
R = random.Random(2027)
while len(oameni) < n_vechi + a.reglaj:
    fem = R.random() < 0.5
    n = f"{R.choice(FEMEI if fem else BARBATI)} {R.choice(NUME)}"
    if n in nume_folosite:
        continue
    nume_folosite.add(n)
    firma = R.choice(FIRME_L)
    om = {"nume": n, "fem": fem, "data": f"{R.randint(1, 28)} {R.choice(LUNI)} {R.randint(1950, 2005)}",
          "oras": R.choice(ORASE), "univ": R.choice(UNIVERSITATI), "spec": R.choice(SPECIALIZARI),
          "firma": firma, "oras_f": FIRME[firma]}
    oameni.append(om)
    bio1.append(biografie(om, False))
    qa.append([{"q": INTREBARI[t].format(N=om["nume"]) + " Răspuns:", "r": " " + om[t], "atr": t} for t in ATR])
os.makedirs(a.iesire, exist_ok=True)
json.dump({"oameni": oameni, "bio1": bio1, "bio5": bio5, "qa": qa, "n_vechi": n_vechi,
           "reglaj": list(range(n_vechi, n_vechi + a.reglaj)),
           "invatare": list(range(0, a.persoane // 2)), "proba": list(range(a.persoane // 2, a.persoane))},
          open(os.path.join(a.iesire, "lume.json"), "w"), ensure_ascii=False)
print(len(oameni), "oameni;", len(ORASE), "orașe;", len(UNIVERSITATI), "universități;", len(SPECIALIZARI),
      "specializări;", len(FIRME), "firme")
print("exemplu (a):", bio1[0])
print("exemplu (b):", bio5[0][0])
print("întrebare:", qa[0][0])
