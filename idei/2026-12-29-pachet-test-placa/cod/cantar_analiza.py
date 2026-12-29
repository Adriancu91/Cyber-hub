# Detectorul de raft stricat ("Cantarul rafturilor"): citeste jurnalul unei antrenari si spune ce raft strica.
# Jurnal = tabel text (CSV), un rand pe pas masurat:  pas, rata, busola_inainte, busola_dupa, n_raft_1, ..., n_raft_R
#   busola_* = pierderea pe ACELASI lot fix de busola, inainte si dupa pasul de reglare; n_raft_i = cate ferestre din raftul i au fost in lot.
# Socoteala: castigul pasului impartit la rata = suma peste rafturi (n_raft_i x valoarea_i); valorile ies din cele mai mici patrate.
# Folosire: python3 cantar_analiza.py jurnal.csv [nume1,nume2,...] [sari_primii_pasi]
import sys, numpy as np
def cantar(J, sari=150):
    J = J[J[:, 0] >= sari]; y = -(J[:, 3] - J[:, 2]) / J[:, 1]; X = J[:, 4:]
    v = np.linalg.lstsq(X, y, rcond=None)[0]
    sig = np.sqrt(((y - X @ v) ** 2).sum() / (len(y) - X.shape[1]) * np.diag(np.linalg.inv(X.T @ X)))
    return v, sig, len(y)
def verdict(v, sig, nume, prag=4.0):
    med = np.median(v); out = []
    for i in np.argsort(v):
        z = (v[i] - med) / sig[i]
        out.append((nume[i], v[i], sig[i], z, 'STRICA' if (z <= -prag and v[i] < 0) else ''))
    return out
if __name__ == '__main__':
    f = sys.argv[1]
    J = np.load(f) if f.endswith('.npy') else np.loadtxt(f, delimiter=',', ndmin=2)
    if f.endswith('.npy'):      # jurnalul vechi al simularii: pas, rata, (dupa - inainte), n_1..n_R  -> il aduc la forma noua
        J = np.column_stack([J[:, 0], J[:, 1], np.zeros(len(J)), J[:, 2], J[:, 3:]])
    R = J.shape[1] - 4
    nume = sys.argv[2].split(',') if len(sys.argv) > 2 else [f'raft{i+1}' for i in range(R)]
    v, sig, n = cantar(J, int(sys.argv[3]) if len(sys.argv) > 3 else 150)
    print(f'{n} pasi masurati, {R} rafturi. Valoare = cat ajuta o fereastra din raft (minus = strica). Abateri = (valoare - mediana) / eroare.')
    for nm, a, s, z, ce in verdict(v, sig, nume): print(f'  {nm:12s} {a:+8.3f} +- {s:.3f}   {z:+6.1f} abateri  {ce}')
