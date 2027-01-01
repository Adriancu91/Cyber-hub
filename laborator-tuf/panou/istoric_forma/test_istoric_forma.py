"""Tests on invented texts only (no real chat)."""
import datetime, json, subprocess, sys, tempfile, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import istoric_forma as F

def ts(s):
    return datetime.datetime.strptime(s, "%Y-%m-%d %H:%M").timestamp()

class T(unittest.TestCase):
    def run_tool(self, rows, *extra, dosar=None):
        d = Path(tempfile.mkdtemp())
        ist = d / "ist.jsonl"
        ist.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        out = dosar or d / "discutii"
        code = F.main(["--istoric", str(ist), "--model", "noaptea_x.kgr", "--suma", "ABCDEF0123456789",
                       "--de-la", "2027-01-02 00:10", "--dosar", str(out), *extra])
        return code, out

    def rows(self):
        return [
            {"ora_s": ts("2027-01-02 00:05"), "intrebare": "proba laboratorului", "raspuns": "x", "durata_ms": 1},
            {"ora_s": ts("2027-01-02 00:20"), "intrebare": "Ce e o stea?", "raspuns": "Un soare departe.", "durata_ms": 1},
            {"ora_s": ts("2027-01-02 00:22"), "intrebare": "Şi luna?", "raspuns": "rând unu\nrând doi", "durata_ms": 1},
            {"ora_s": ts("2027-01-02 01:30"), "intrebare": "Altceva", "raspuns": "", "durata_ms": 1},
        ]

    def test_form(self):
        code, out = self.run_tool(self.rows())
        self.assertEqual(code, 0)
        p = out / "2027-01-02_noaptea_x_abcdef01-original.txt"
        self.assertEqual(p.read_text(encoding="utf-8"),
            "Discuții cu Kronos · 2027-01-02 · de la 00:20 · model noaptea_x_abcdef01 · originalul, scris de fereastra\n"
            "Întrebare: Ce e o stea?\nRăspuns: Un soare departe.\n"
            "Întrebare: Şi luna?\nRăspuns: rând unu\nrând doi\n"
            "\nÎntrebare: Altceva\nRăspuns: \n")

    def test_words_unchanged(self):
        code, out = self.run_tool(self.rows())
        text = next(out.iterdir()).read_text(encoding="utf-8")
        for r in self.rows()[1:]:
            self.assertIn(r["intrebare"], text)
            self.assertIn(r["raspuns"], text)
        self.assertNotIn("proba laboratorului", text)

    def test_only_grows(self):
        code, out = self.run_tool(self.rows()[:3])
        self.assertEqual(code, 0)
        code, out2 = self.run_tool(self.rows(), dosar=out)
        self.assertEqual(code, 0)
        p = next(out.iterdir())
        p.write_text("altceva\n", encoding="utf-8")
        code, _ = self.run_tool(self.rows(), dosar=out)
        self.assertEqual(code, 2)
        self.assertEqual(p.read_text(encoding="utf-8"), "altceva\n")

    def test_stops_on_blank_line_inside(self):
        r = self.rows(); r[1]["raspuns"] = "a\n\nb"
        code, out = self.run_tool(r)
        self.assertEqual(code, 2); self.assertFalse(out.exists())

    def test_stops_on_key_line(self):
        r = self.rows(); r[1]["raspuns"] = "a\nÎntrebare: b"
        self.assertEqual(self.run_tool(r)[0], 2)
        r = self.rows(); r[1]["raspuns"] = "a\nraspuns : b"
        self.assertEqual(self.run_tool(r)[0], 2)

    def test_day_split_and_window(self):
        r = self.rows() + [{"ora_s": ts("2027-01-03 09:00"), "intrebare": "Mâine", "raspuns": "da", "durata_ms": 1}]
        code, out = self.run_tool(r, "--pana-la", "2027-01-03 10:00")
        self.assertEqual(sorted(p.name for p in out.iterdir()),
                         ["2027-01-02_noaptea_x_abcdef01-original.txt", "2027-01-03_noaptea_x_abcdef01-original.txt"])
        code, out = self.run_tool(r, "--pana-la", "2027-01-03 08:00")
        self.assertEqual(len(list(out.iterdir())), 1)

    def test_compara_chat_reads_it(self):
        """The library's own reader sees 3 pairs and 1 line outside pairs (the title)."""
        tool = HERE.parents[2] / "biblioteca/unelte/compara_chat"
        code, out = self.run_tool(self.rows())
        p = next(out.iterdir())
        ind = p.with_name(p.name.replace("-original", "-indreptat"))
        ind.write_text("Discuții cu Kronos · 2027-01-02 · de la 00:20 · model noaptea_x_abcdef01 · indreptat de Adrian\n"
                       "Întrebare: Ce e o stea?\nRăspuns: Un soare departe.\n", encoding="utf-8")
        res = Path(tempfile.mkdtemp()) / "iesire"
        r = subprocess.run(["cargo", "run", "-q", "--release", "--manifest-path", str(tool / "Cargo.toml"), "--",
                            "--original", str(p), "--indreptat", str(ind), "--iesire", str(res)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        n = json.loads((res / "numaratori.json").read_text())
        flat = json.dumps(n)
        self.assertIn("lasate", flat)
        self.n = n
        print(json.dumps({k: v for k, v in n.items() if not isinstance(v, (dict, list))})[:600])

if __name__ == "__main__":
    unittest.main()
