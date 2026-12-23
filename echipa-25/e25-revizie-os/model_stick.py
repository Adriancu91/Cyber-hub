#!/usr/bin/env python3
"""e25-revizie-os, zona 1: modelul de cost al unei copii mari pe stick (SIMULARE pe procesor, fara placa).

Numara comenzile USB pe care le trimite codul OS-ului (citit in `kernel/src/fs/fat32.rs` si
`kernel/src/drivers/usb/storage.rs`, `main` 1e5fb4ad / eea08362) pentru o copie de 392 MB, apoi pune timpi pe comanda
potriviti pe doua masuratori de pe placa (rezultate/os-automat din hub). Cifrele de timp sunt PROBABILE (un model);
numerele de comenzi sunt din citirea codului si se pot verifica in QEMU cu `usb timp` si CHAIN_STEPS.
Nimic copiat: scris de noi.
"""
import math

SIZE = 392_361_792          # modelul K-C1 (placa/COADA.md, 23 dec 14:48)
CLUSTER = 32 * 1024         # clusterul stick-ului (docs/plans/P6-592.md: "marimea / 32 KiB")
PER_FAT_SECTOR = 128        # intrari FAT intr-un sector de 512 octeti
DIR_CLUSTERS = 2            # lookup: radacina + dosarul tinta (cate un cluster fiecare)


def piece_cost(piece, chain_len, walk, usb_w, usb_r, merged_meta=False, cached_lookup=False):
    """Comenzile USB ale unui fs::write de `piece` octeti la capatul unui fisier cu `chain_len` clustere.
    Intoarce (scrieri de date, scrieri mici, citiri)."""
    new = piece // CLUSTER
    data_w = math.ceil(piece / usb_w)                  # storage.rs: WRITE(10) de cel mult usb_w octeti
    lookup_r = 0 if cached_lookup else DIR_CLUSTERS * math.ceil(CLUSTER / usb_r)
    walk_r = math.ceil(chain_len / PER_FAT_SECTOR) if walk else 1   # chain() sau tail() (o intrare citita)
    alloc_scan_r = math.ceil(new / PER_FAT_SECTOR)      # alloc_run: sectoarele FAT cautate
    fats = 2
    if merged_meta:
        # propunerea C3: legaturile noi + legatura vechiului capat intr-o singura rescriere a sectorului FAT
        # (pe fiecare copie), FSInfo si intrarea din dosar abia la golire / redenumire
        meta_w, meta_r = fats, fats
    else:
        # alloc_run: sector FAT citit + scris pe fiecare copie; FSInfo citit + scris;
        # write(): set_fat_keep (vechiul capat -> primul nou) citit + scris pe fiecare copie; update_entry citit + scris
        meta_w = fats + 1 + fats + 1
        meta_r = fats + 1 + fats + 1
    reads = lookup_r + walk_r + alloc_scan_r + meta_r
    return data_w, meta_w, reads


def copy_counts(piece, walk, usb_w=4096, usb_r=4096, merged_meta=False, cached_lookup=False, size=SIZE, reread=True):
    pieces = math.ceil(size / piece)
    dw = mw = r = 0
    for k in range(pieces):
        a, b, c = piece_cost(piece, k * (piece // CLUSTER), walk, usb_w, usb_r, merged_meta, cached_lookup)
        dw, mw, r = dw + a, mw + b, r + c
    if reread:
        # recitirea copiei: fs::read in bucati de `piece`, fiecare = lookup + READ_RUN 64 KiB impartit in usb_r
        lookup_r = 0 if cached_lookup else DIR_CLUSTERS * math.ceil(CLUSTER / usb_r)
        r += pieces * lookup_r + math.ceil(size / usb_r) + math.ceil(size / CLUSTER / PER_FAT_SECTOR)
    return dw, mw, r


def fit():
    """Doua necunoscute (t_w = o scriere de 4 KiB sau mai mica, t_r = o citire de 4 KiB) din doua masuratori."""
    # (1) antrenare model-pe-stick (bucati de 1 MiB, lantul parcurs, scrie + reciteste): 778 s, 938 s (18 dec), 1102 s (21 dec)
    w1d, w1m, r1 = copy_counts(1 << 20, walk=True)
    # (2) copiaza prin punte la cand-801d (bucati de 64 KiB, lantul parcurs): 344 457 216 octeti scrisi in ~1 413 s
    #     (13:32:12 -> 13:55:50 = 1 418 s, minus ~5 s pentru SHA-256 pe sursa de pe /disk); fara recitire
    w2d, w2m, r2 = copy_counts(64 << 10, walk=True, size=344_457_216, reread=False)
    out = []
    for t1 in (778, 938, 1102):
        t2 = 1413
        a1, b1, a2, b2 = w1d + w1m, r1, w2d + w2m, r2
        det = a1 * b2 - a2 * b1
        tw = (t1 * b2 - t2 * b1) / det
        tr = (a1 * t2 - a2 * t1) / det
        out.append((t1, tw, tr))
    return (w1d, w1m, r1), (w2d, w2m, r2), out


def main():
    m1, m2, sols = fit()
    print("Masuratoarea 1 (model-pe-stick, 1 MiB, inainte de P6-592): scrieri date %d, scrieri mici %d, citiri %d" % m1)
    print("Masuratoarea 2 (copiaza, 64 KiB, cand-801d, 344 MB):         scrieri date %d, scrieri mici %d, citiri %d" % m2)
    for t1, tw, tr in sols:
        print("  potrivire cu %4d s: t_w = %.2f ms pe scriere, t_r = %.2f ms pe citire" % (t1, tw * 1000, tr * 1000))
    # Timpii folositi mai departe: t_r = 0,8 ms (antrenare copiaza-pachet citeste de pe stick cu ~5 MB/s = 4 KiB in
    # <= 0,8 ms, rezultate/os-automat/2026-12-20) si t_w din masuratoarea 2 cu acest t_r.
    tr = 0.0008
    tw = (1413 - m2[2] * tr) / (m2[0] + m2[1])
    t1 = (m1[0] + m1[1]) * tw + m1[2] * tr
    print("Ales: t_r = 0.80 ms (masurat), t_w = %.2f ms (din masuratoarea 2); verificare: model-pe-stick ar lua %.0f s"
          " (masurat 778-1102 s)" % (tw * 1000, t1))
    print()
    variants = [
        ("A  cand-801d: copiaza in bucati de 64 KiB, lantul parcurs", dict(piece=64 << 10, walk=True)),
        ("B  doar P6-591: bucati de 1 MiB, lantul parcurs", dict(piece=1 << 20, walk=True)),
        ("C  main acum (P6-591 + P6-592)", dict(piece=1 << 20, walk=False)),
        ("D  C + metadate o data pe bucata + lookup tinut minte", dict(piece=1 << 20, walk=False, merged_meta=True, cached_lookup=True)),
        ("E  D + citiri de 64 KiB (`usb citire mare`)", dict(piece=1 << 20, walk=False, merged_meta=True, cached_lookup=True, usb_r=64 << 10)),
    ]
    print("Copia de 392 MB pe stick (scriere + recitire; fara SHA-256-ul sursei de pe /disk):")
    base = None
    for name, kw in variants:
        dw, mw, r = copy_counts(**kw)
        t = (dw + mw) * tw + r * tr
        base = base or t
        print("  %-58s scrieri %6d + %5d mici, citiri %6d -> ~%4.0f s (~%4.1f min, %.2f MB/s, x%.1f)"
              % (name, dw, mw, r, t, t / 60, SIZE / 1e6 / t, base / t))
    # F: scrieri de 64 KiB pe comanda. Timpul unei comenzi de 64 KiB NU se stie fara placa: doua margini.
    dw, mw, r = copy_counts(piece=1 << 20, walk=False, merged_meta=True, cached_lookup=True, usb_r=64 << 10, usb_w=64 << 10)
    for label, t64 in (("timpul unei scrieri e mai ales pe comanda (64 KiB ~ 1,5 x t_w)", 1.5 * tw),
                       ("timpul e mai ales pe octet (64 KiB ~ 16 x t_w, fara castig)", 16 * tw)):
        t = dw * t64 + mw * tw + r * tr
        print("  F  E + scrieri de 64 KiB, daca %-50s -> ~%4.0f s (~%4.1f min, %.2f MB/s, x%.1f)"
              % (label, t, t / 60, SIZE / 1e6 / t, base / t))
    # Partea fiecarei cauze la A
    dw, mw, r = copy_counts(piece=64 << 10, walk=True)
    _, _, r_nowalk = copy_counts(piece=64 << 10, walk=False)
    walk_r = r - r_nowalk
    tot = (dw + mw) * tw + r * tr
    print()
    print("La A, unde se duce timpul: scrieri de date %.0f %%, scrieri mici (FAT/FSInfo/intrare) %.0f %%, parcurgerea lantului"
          " %.0f %%, celelalte citiri %.0f %%" % (100 * dw * tw / tot, 100 * mw * tw / tot, 100 * walk_r * tr / tot,
                                                  100 * r_nowalk * tr / tot))


if __name__ == "__main__":
    main()
