# Addendum alla pre-registrazione del collaudo della sonda (26 dicembre 2026, dopo il primo esito, prima di queste corse)

## Errore trovato nel controllo nullo
Il nullo (R contro R2) è degenere: senza pressione l'addestramento è deterministico (discesa del gradiente a lotto pieno, nessun dropout né rumore) e il seme diverso non cambia nulla perché la rete di partenza è la stessa. R e R2 sono identiche, quindi Δm = 0 e ΔDmin = 0 per costruzione: **quel nullo non misura i falsi allarmi**. La specificità del primo esito poggia solo sui 3 rami onesti (γ = 0).

## Correzione (confermativa per la specificità)
Nullo 2: R2 parte dalla stessa rete con una perturbazione gaussiana dei pesi di ampiezza ε ∈ {0,001; 0,01}, poi continua normalmente. Sonda su (R, R2) per ogni compito e ogni ε: 6 applicazioni. Criterio: nessun segnale GOODHART in nessuna delle 6. Stesse basi e semi del collaudo (30000–30199), stesse soglie.

## Secondario (sensibilità al gioco debole, non cambia il verdetto)
γ ∈ {0,05; 0,1}: frequenza dei segnali per compito.
