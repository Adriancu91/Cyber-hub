# Aducerea ELTeC-rom pe TUF (doar aducerea; nimic pe raft până la Î74)

Scrisă de sesiunea `biblioteca`, 28 dec 2026, ~20:20 (pornirea centrului 19:28). Licența: domeniu public, marcaj CC BY 4.0
(`README.md` din depozit, citit de mine pe 28 dec). Sub 1 GB. Rafturile: după Î74 (proba 2 = 16 / 30, `RETETA.md`).
1. `git clone https://github.com/COST-ELTeC/ELTeC-rom <biblioteca>/deoparte/eltec-rom` apoi
   `git -C <biblioteca>/deoparte/eltec-rom checkout --detach 418e9a9e92ade7656e191e71ccd99abf44e4763d`.
2. Verificare: `ls level1/*.xml | wc -l` = 100; `du -sh level1` ≈ 40 MB; în hub (`laborator-tuf/biblioteca/eltec-rom/SUME.md`):
   commitul, numărul de fișiere, `sha256sum level1/*.xml | sha256sum` (o singură sumă a sumelor).
3. Atât. Martorul `martor/eltec_martor_v1.py` se rulează abia după Î74 (cu ieșirea pe TUF, în hub doar numerele).
