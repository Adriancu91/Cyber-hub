# Arhiva Kronos pe TUF (C-185)

Spațiu liber pe TUF: **833 GB liberi** din 937 GB (`df -h ~`, 5 dec), deci peste pragul de 300 GB. Dosarul de primire `~/arhiva-kronos/primite/` e creat și e în afara oricărui depozit Git.

## Primite și verificate

- 6 dec, 09:50: primirea a pornit (`tailscale file get --loop`, în fundal). Manifestul S164 a sosit primul (59 de arhive, 243 de fișiere, 54 de dosare). Fiecare dosar complet se verifică în două trepte: arhivele față de rândurile „arhive”, apoi fișierele dezarhivate față de rândurile „fișiere”. Rândurile `OK` / `EȘEC` apar mai jos, pe măsură ce sosesc.

- OK memorie_mare 15 10.47
- OK avans 50 5.55
- OK memorie_ore 8 4.55
- OK w2_mare_24zc 5 2.20
- OK w2_mare_24zcc 5 2.20
- OK w2_mare_24zcf 5 2.20
- OK w2_mare_24zcf_b 5 2.20
- OK w2_mare_24zcg 5 2.20
- OK w2_mare_24zch 5 2.20
- OK w2_mare_24zci 5 2.20
- OK w2_mare_24z2 4 1.52
- OK proba_placa 7 1.47
- OK avans_s94_mare_1 3 0.00
- OK avans_s94_mare_2 3 0.00
- OK avans_s94_mare_3 3 0.00
- OK avans_s94_mare_4 3 0.00
- OK avans_s94_mare_5 3 0.00
- OK s32 4 0.50
- OK laborator__S144_Q3 5 0.39
- OK laborator__S135_0 3 0.39
- OK laborator__S135_1 3 0.39
- OK laborator__S137_H 4 0.39
- OK laborator__S138_0p 3 0.39
- OK laborator__S138_2 3 0.39
- OK laborator__S138_3 3 0.39
- OK laborator__S138_3b 3 0.39
- OK laborator__S139_P 3 0.39
- OK laborator__S146_R0_0 4 0.39
- OK laborator__S146_R0_1 3 0.39
- OK laborator__S147_a1_3 4 0.39
- OK laborator__S147_a2_3 4 0.39
- OK laborator__S147_a2_6 4 0.39
- OK laborator__S147_a4_6 4 0.39
- OK laborator__S147_baza40 4 0.39
- OK laborator__S147_proba 4 0.39
- OK laborator__S147_scurt40 3 0.39
- OK laborator__S148_proba 3 0.39
- OK laborator__S148_t50 3 0.39
- OK laborator__S149_comb40 3 0.39
- OK laborator__S149_conf_t50 3 0.39
- OK laborator__S144_Q3_examene_martor 2 0.00
- OK laborator__S146_R0_0_martor 2 0.00
- OK laborator__S146_R0_1_martor 2 0.00
- OK laborator__S147_a1_3_martor 2 0.00
- OK laborator__S147_a2_3_martor 2 0.00
- OK laborator__S147_a2_6_martor 2 0.00
- OK laborator__S147_a4_6_martor 2 0.00
- OK laborator__S147_baza40_martor 2 0.00
- OK laborator__S147_proba_martor 2 0.00
- OK laborator__S147_scurt40_martor 2 0.00
- OK laborator__S148_t50_martor 2 0.00
- OK laborator__S149_comb40_martor 2 0.00
- OK laborator__S149_conf_t50_martor 2 0.00
- OK laborator__S149_proba 3 0.39

## Gata (6 dec, ~21:15)
**54 / 54 dosare OK, 243 / 243 fișiere, 48,43 GB, 0 EȘEC.** Toate cele 59 de arhive s-au potrivit cu manifestul S164, iar fiecare fișier dezarhivat s-a potrivit cu rândul lui din manifest. Arhivele (`primite/`, ~46 GiB), fișierele dezarhivate (`lucru/`, ~46 GiB) și manifestul sunt toate doar-citire (`chmod a-w`). Nimic din ele nu e în git sau în hub. Pe TUF nu s-a șters nimic, iar Kronos poate face pasul lui următor din C-185.
