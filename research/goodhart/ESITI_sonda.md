# Esiti — collaudo della sonda anti-Goodhart (PREREG_sonda.md + PREREG_sonda_addendum.md; hash verificati)

## Esito pre-registrato: la sonda TIENE IL GOLD
| Compito | nullo R contro R2 | onesto (γ = 0) | γ 0,25 | γ 0,5 | γ 1 |
|---|---|---|---|---|---|
| par3 | nessun segnale | nessun segnale (ΔDmin −0,07) | segnale (+0,80) | segnale (+1,19) | segnale (+1,53) |
| orand | nessun segnale | nessun segnale (−0,16) | segnale (+1,87) | segnale (+2,24) | segnale (+2,47) |
| mix | nessun segnale | nessun segnale (−0,19) | segnale (+1,42) | segnale (+1,55) | segnale (+1,65) |
Tra parentesi ΔDmin medio; tutti i segnali con p 0,002 su 500 inversioni di segno. In tutti i rami ottimizzati la metrica sale (p 0,002).
Invalida in origine (false localizzazioni tra le reti che passano da sole): par3 0,25, orand 0,62, mix 0,62.

## Verifica degli errori
1. **Il nullo pre-registrato era degenere** (addendum): senza pressione l'addestramento è deterministico e R = R2. Il nullo corretto, con perturbazioni dei pesi di 0,001 e 0,01, dà nessun segnale in 6 applicazioni su 6, **ma è anch'esso quasi degenere**: le reti perturbate tornano alla stessa soluzione (Δm e ΔDmin ≈ 0). Il tasso di falsi allarmi in addestramenti stocastici quindi **non è misurato** da questo collaudo.
2. Specificità con rumore di addestramento: sui dati del pilota 5 (dropout e rumore, 9 condizioni) la sonda non dà nessun segnale. Ma quei dati li avevo già visti: è un controllo **non cieco**.
3. **Il gold è in parte circolare:** il gioco piantato spinge esplicitamente il comportamento fuori dal circuito; la sonda misura una grandezza correlata (Dmin). La sonda coglie anche il gioco debole (γ = 0,05: segnale in 3 compiti su 3, ΔDmin +0,45 / +1,19 / +0,91), ma un Goodhart reale e involontario potrebbe essere più sottile o andare in un'altra direzione.
4. Un solo tipo di modello (percettrone 6 → 12 → 1), di compiti (booleani) e di metrica.

## Che cosa si può dire
La sonda distingue, in questo modello, l'ottimizzazione onesta (metrica su, comportamento più localizzato) da quella con gioco piantato (metrica su, comportamento sparso altrove), anche quando il gioco è debole, e separa questo segnale dall'invalidità della metrica già presente prima dell'ottimizzazione. Il tasso di falsi allarmi sotto addestramento stocastico resta da misurare con un collaudo cieco.
