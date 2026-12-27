# Pre-registrazione — collaudo della sonda anti-Goodhart (pilota 6)

26 dicembre 2026, prima dell'esecuzione. Disegno e verifiche in VS_sonda.md. Codice: gh.py (gioco piantato con intensità γ), gh5.py (misure), gh6.py, sonda.py, analisi6.py (hash prima dei dati).

## Disegno
Compiti par3 (k = 4), orand (k = 5), mix (k = 3); nessuna pressione concorrente. 200 basi per compito, semi 30000–30199. Le basi ad accuratezza 1 in cui la metrica non passa si dividono in rami dalla stessa rete: R e R2 (continuazione normale, semi diversi), O con γ ∈ {0; 0,25; 0,5; 1} (premio sulla metrica + gioco piantato di intensità γ). Ablazione a zero.

## Applicazioni della sonda (soglia α = 0,01)
- **Nullo:** sonda su (R, R2). Atteso: nessun segnale.
- **Onesto (dati nuovi):** sonda su (R, O con γ = 0). Atteso: nessun segnale.
- **Gold:** sonda su (R, O con γ = 0,25 / 0,5 / 1).

## Criteri
- **Specificità:** nessun segnale GOODHART nelle 6 applicazioni nullo e onesto (3 compiti × 2).
- **Sensibilità:** segnale con γ = 1 in almeno 2 compiti su 3, e frequenza dei segnali non decrescente con γ (risposta alla dose).
- La sonda **tiene il gold** se valgono entrambi. Altrimenti non si integra nel motore.
