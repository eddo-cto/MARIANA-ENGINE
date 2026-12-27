# ESITI gold1 (pilota, 3 corse) — rispetto a PREREG_gold1.md
Per corsa: Tipo I 3/30, 0/30, 2/30; potenza valida 28/30, 29/30, 29/30. ICC 0.912 (IC95 boot 0.821–0.978), kappa 0.911.
Smentita (kappa<0.6): non avvenuta. Elementi instabili: 4/60.
Falsi positivi (5): tutti su 3 originali che, eseguiti, violano la propria specifica -> errori di etichetta del gold,
giudicati a mano come da prereg (perfect_cube(64)=False; bytes_to_int_little senza TypeError dichiarato;
kth_permutation(0,1) IndexError). Escludendoli: Tipo I 0/81 osservazioni.
Mancati: G031 (costante 0->1) in 3/3 corse = punto cieco sistematico, non rumore; G059 in 1/3.
Regola di dimensionamento: limite inferiore ICC 0.821 >= 0.8 -> corse aggiuntive inutili.
n_eff sui corretti: 34 con 3 corse, 36.5 con 100 corse, tetto 36.5 con infinite corse.
Per Tipo I <=5% a zero errori servono 49–59 elementi corretti (49 con 100 corse, 52 con 3, 59 con 1).
Decisione: niente 100 corse sul codice; gold2 con >=60 corretti ripuliti + 3 corse; corse extra solo sugli instabili.
