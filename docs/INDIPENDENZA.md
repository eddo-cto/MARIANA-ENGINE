# Processo di indipendenza (avviato il 27 dicembre 2026)

Livelli: 1 = stesso modello; 2 = altro modello dello stesso fornitore; 3 = altro fornitore; 4 = persona esperta.
Regola: un revisore esterno si **tara prima** di usarlo; un revisore che non trova nulla rende il livello 3 solo nominale
(il core lo segnala come LEVEL-3 NOMINAL quando l'occhio non conferma nulla di ancorato).

## Revisori locali (Ollama, sul computer dell'autore, raggiunti dal browser integrato dell'app Claude)
| Identità | Fornitore | Demolizioni false (tipo I) | Difetti trovati (potenza) | Note |
|---|---|---|---|---|
| ollama:qwen2.5:7b | Alibaba | 0/48 (IC 0–7%) | 1/12 (8%) | quasi cieco: non condanna quasi nulla |
| ollama:llama3.1:8b | Meta | 0/48 (IC 0–7%) | 1/12 (8%) | idem; un elemento sbagliato (A21) è andato in tempo scaduto e conta come non condannato |
Batteria general-v3 (cieca), registrata in `benchmarks/type1_calibration/_calibration.jsonl`. I due modelli hanno trovato
errori diversi (uno ciascuno): nessuna sovrapposizione.

## Cosa vale e cosa no
- Con questi revisori il motore può dichiarare **livello 3 nominale**: un secondo fornitore ha guardato. Non può
  dichiarare un livello 3 corroborativo: con potenza dell'8%, un "non confermo" non significa nulla e un "confermo"
  va contato solo se il rilievo è ancorato.
- La conferma esterna si applica alle condanne più forti, con il passo citato e il contesto; un'accusa di
  incoerenza tra due sezioni mostra al revisore un solo lato, quindi è strutturalmente difficile da confermare.
- Per un'indipendenza vera servono un modello locale più grande (≥ 30–70 miliardi di parametri) o un altro fornitore
  via API, tarati sulla stessa batteria, e poi la persona esperta (livello 4).

## Problemi incontrati
- Il terminale sul computer dell'autore non vede Ollama: si passa dal browser integrato (stessa origine, nessun CORS).
- Richieste in parallelo saturano Ollama (una alla volta) e le connessioni del browser: usare un esecutore
  sequenziale con limite di tempo e salvataggio a ogni risposta (localStorage).
- Su CPU un 7–8B impiega ~5 s per un'affermazione breve e ~2 minuti per un passo di consulenza con contesto.
