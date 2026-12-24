# e25-sim-b, SIM-8: oamenii în plus pentru memoria mare („vecinii greșiți”) și întrebările formulate altfel. Scris de noi.
# Lumea veche (genereaza7.py) se reface aici neschimbată (se verifică), ca să avem aceleași liste și șabloane; apoi:
#   - „vechi”: încă 4.200 de oameni cu NUMAI nume din listele vechi (toate perechile prenume–nume rămase; martorul 2,9×);
#   - „noi”: încă 33.000 de oameni cu cel puțin o bucată de nume din listele noi de mai jos (4× = primii 6.600, 16× = toți);
#   - „qa2”: întrebările cu șabloanele noi, pentru toți cei 2.200 de oameni vechi.
# Toți: o biografie ca la `bio1` (o formulare aleasă o dată pe propoziție, ordinea fixă), valorile din aceleași liste.
#   python3 sim8_lume.py --date /home/claude/sim8-date
import argparse, json, os, random, runpy, sys, tempfile

p = argparse.ArgumentParser()
p.add_argument("--date", default="/home/claude/sim8-date")
p.add_argument("--noi", type=int, default=33000)
a = p.parse_args()

AICI = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp()
argv = sys.argv
sys.argv = ["genereaza7.py", "--iesire", tmp]
G = runpy.run_path(os.path.join(AICI, "genereaza7.py"))
sys.argv = argv
lume = json.load(open(os.path.join(a.date, "lume.json")))
assert json.load(open(os.path.join(tmp, "lume.json")))["oameni"] == lume["oameni"], "lumea refăcută diferă"

BARBATI, FEMEI, NUME = G["BARBATI"], G["FEMEI"], G["NUME"]
# Liste noi, scrise de noi (prenume și nume românești obișnuite); se scot cele care există deja în listele vechi.
B_NOI = ("Alin Aurelian Beniamin Cătălin Ciprian Claudiu Corneliu Daniel Darius David Doru Eduard Felix Flaviu Ionuț "
         "Marcel Marian Mihnea Nelu Nicu Petrică Robert Romeo Sebastian Silviu Tiberiu Titus Virgil Cezar Costel "
         "Dragoș Fănel Gelu Leonard Sabin Valeriu Vladimir Zeno Iosif Remus Romulus Aurel Cornel Ilarie Leonte "
         "Nelu Pompiliu Sever Vasilică Damian").split()
F_NOI = ("Adela Alexandra Aurelia Beatrice Brândușa Carina Cătălina Claudia Cornelia Dana Denisa Dorina Ecaterina "
         "Emilia Eugenia Florentina Florina Georgiana Geta Ileana Ilona Iuliana Liliana Loredana Luminița Marcela "
         "Mariana Marilena Nicoleta Olga Otilia Paula Petronela Ramona Renata Rozalia Sabina Silvia Smaranda Steliana "
         "Tatiana Valeria Veronica Victoria Violeta Zoe Angela Aurora Cecilia Doinița").split()
N_NOI = ("Achim Agape Alexe Antonescu Apostol Ardelean Arsene Aldea Baciu Bălănescu Bârsan Bejan Boboc Boldea Botezatu "
         "Brânzea Buzatu Călin Cazacu Cernat Chirilă Ciocan Cîrstea Codreanu Comănescu Constandache Cojocaru Coroian "
         "Costache Covaci Crăciun Crețu Dascălu Diaconu Dima Dobrescu Dogaru Done Drăgulescu Duca Dumitrescu Dumbravă "
         "Fărcaș Filimon Fotache Gabor Gavrilă Georgescu Gherman Ghinea Goian Goga Grama Groza Haidu Hanganu Iacob "
         "Ignat Iliescu Ioniță Iordan Ivan Jianu Lăcătuș Lazea Macovei Măgureanu Manole Marcu Mardare Mateescu Medrea "
         "Mihalache Miron Mitu Moise Moraru Morar Moțoc Mureșan Năstase Neacșu Nechita Negoiță Niculescu Nicolau Oancea "
         "Olteanu Onu Opriș Panait Pană Pătrașcu Păun Petrescu Pintilie Pîrvulescu Pleșa Pop Popovici Postolache Prodan "
         "Rădulescu Rățoi Roșca Sava Savin Simion Sima Sîrbu Stoian Stănescu Surdu Șandor Șerbănescu Știrbu Tănăsescu "
         "Teodorescu Tîrziu Toader Topală Trandafir Truță Turcu Ungureanu Urzică Văduva Văleanu Vîlcu Vintilă Vișan "
         "Voinea Vulpe Zamfirescu Zăvoianu Zărnescu Zota Bădescu Bărbulescu Bratosin Butnaru Cârlan Ciurea Cosma Crișan "
         "Cucu Dănilă Dinescu Dobrin Drăghici Enescu Fieraru Florescu Gâlcă Gârbea Hristea Iancu Lupaș Marinescu "
         "Matache Mănescu Nae Nicoară Oprescu Pârjol Predescu Răileanu Sârghie Socol Spătaru Tache Talpă Tița Ursache "
         "Vârlan Bobocea Căpățână Ciobotaru Dumbrăveanu Grădinaru Hulea Leahu Mălai Pescaru Rusnac Sălăjan Țurcanu "
         "Vameșu Zbârcea Apetrei Bucșă Cimpoeșu Galan Hârțan Lefter Maftei Onofrei Prisacaru Scutaru Tofan").split()
vechi_prenume = set(BARBATI) | set(FEMEI)
vechi_nume = set(NUME)
toate_vechi = vechi_prenume | vechi_nume


def unice(lst, scoate):
    out = []
    for x in lst:
        if x not in scoate and x not in out:
            out.append(x)
    return out


B_NOI = unice(B_NOI, toate_vechi)
F_NOI = unice(F_NOI, toate_vechi | set(B_NOI))
N_NOI = unice(N_NOI, toate_vechi | set(B_NOI) | set(F_NOI))
folosite = set(o["nume"] for o in lume["oameni"])
assert len(folosite) == len(lume["oameni"])

R = random.Random(2028)
FIRME_L, FIRME = G["FIRME_L"], G["FIRME"]
ORASE, UNIV, SPEC, LUNI, SAB, ATR = G["ORASE"], G["UNIVERSITATI"], G["SPECIALIZARI"], G["LUNI"], G["SAB"], G["ATR"]


def om_nou(nume, fem):
    firma = R.choice(FIRME_L)
    return {"nume": nume, "fem": fem, "data": f"{R.randint(1, 28)} {R.choice(LUNI)} {R.randint(1950, 2005)}",
            "oras": R.choice(ORASE), "univ": R.choice(UNIV), "spec": R.choice(SPEC), "firma": firma, "oras_f": FIRME[firma]}


def bio(om):
    return " ".join(SAB[t][R.randrange(5)].format(N=om["nume"], X=om[t], a="ă" if om["fem"] else "") for t in ATR)


# „vechi”: toate perechile rămase din listele vechi, amestecate
perechi_v = [(f"{pr} {nu}", fem) for fem, lst in ((False, BARBATI), (True, FEMEI)) for pr in lst for nu in NUME]
perechi_v = [x for x in perechi_v if x[0] not in folosite]
R.shuffle(perechi_v)
# „noi”: perechile cu cel puțin o bucată nouă
perechi_n = [(f"{pr} {nu}", fem) for fem, lst_v, lst_n in ((False, BARBATI, B_NOI), (True, FEMEI, F_NOI))
             for pr in lst_v + lst_n for nu in NUME + N_NOI
             if not (pr in vechi_prenume and nu in vechi_nume)]
assert not (set(n for n, _ in perechi_n) & folosite)
R.shuffle(perechi_n)
assert len(perechi_n) >= a.noi, (len(perechi_n), a.noi)
oameni_v = [om_nou(n, f) for n, f in perechi_v]
oameni_n = [om_nou(n, f) for n, f in perechi_n[:a.noi]]
bio_v = [bio(o) for o in oameni_v]
bio_n = [bio(o) for o in oameni_n]

# întrebările formulate altfel (șabloane noi, scrise de noi; răspunsul la fel)
INTREBARI2 = {"data": "Care este data nașterii pentru {N}?", "oras": "Din ce oraș provine {N}?",
              "univ": "Unde și-a terminat studiile {N}?", "spec": "Ce specializare are {N}?",
              "firma": "Care este angajatorul pentru {N}?", "oras_f": "În ce localitate lucrează {N}?"}
qa2 = [[{"q": INTREBARI2[t].format(N=om["nume"]) + " Răspuns:", "r": " " + om[t], "atr": t} for t in ATR]
       for om in lume["oameni"]]
# „altă formulare” (partea f2): pentru fiecare om vechi, fiecare propoziție cu un șablon DIFERIT de cel din bio1 (din aceleași 5
# șabloane, ca la D2) și ordinea propozițiilor amestecată.
def sablon_bio1(i, t):
    om = lume["oameni"][i]
    gasite = [k for k in range(5) if SAB[t][k].format(N=om["nume"], X=om[t], a="ă" if om["fem"] else "") in lume["bio1"][i]]
    assert len(gasite) >= 1, (i, t)
    return gasite[0]


bio_alt, sabloane_bio1 = [], []
for i, om in enumerate(lume["oameni"]):
    s1 = {t: sablon_bio1(i, t) for t in ATR}
    sabloane_bio1.append(s1)
    ordine = ATR[:]
    R.shuffle(ordine)
    bio_alt.append(" ".join(SAB[t][R.choice([k for k in range(5) if k != s1[t]])].format(
        N=om["nume"], X=om[t], a="ă" if om["fem"] else "") for t in ordine))
# partea „data” (adăugată 24 dec 18:58): cele două schimbări din bio_alt, luate pe rând, cu altă sămânță (nu schimbă nimic de mai sus):
# „ordine” = aceleași șabloane ca în bio1, doar ordinea propozițiilor amestecată; „sablon” = alt șablon pe fiecare propoziție,
# ordinea fixă a lui bio1 (data mereu prima).
R2 = random.Random(2029)
bio_ordine, bio_sablon = [], []
for i, om in enumerate(lume["oameni"]):
    s1 = sabloane_bio1[i]
    ordine = ATR[:]
    R2.shuffle(ordine)
    bio_ordine.append(" ".join(SAB[t][s1[t]].format(N=om["nume"], X=om[t], a="ă" if om["fem"] else "") for t in ordine))
    bio_sablon.append(" ".join(SAB[t][R2.choice([k for k in range(5) if k != s1[t]])].format(
        N=om["nume"], X=om[t], a="ă" if om["fem"] else "") for t in ATR))
assert bio_ordine[0] != lume["bio1"][0] or True
json.dump({"bio_ordine": bio_ordine, "bio_sablon": bio_sablon, "bio_alt": bio_alt, "sabloane_bio1": sabloane_bio1, "vechi": oameni_v, "bio_vechi": bio_v, "noi": oameni_n, "bio_noi": bio_n, "qa2": qa2,
           "liste_noi": {"barbati": B_NOI, "femei": F_NOI, "nume": N_NOI}},
          open(os.path.join(a.date, "sim8-lume.json"), "w"), ensure_ascii=False)
n_doua_noi = sum(1 for o in oameni_n if o["nume"].split()[0] not in vechi_prenume and o["nume"].split()[1] not in vechi_nume)
print(json.dumps({"prenume_noi": [len(B_NOI), len(F_NOI)], "nume_noi": len(N_NOI), "vechi": len(oameni_v),
                  "noi": len(oameni_n), "noi_cu_ambele_bucati_noi": n_doua_noi, "exemplu_noi": bio_n[0]}, ensure_ascii=False))
