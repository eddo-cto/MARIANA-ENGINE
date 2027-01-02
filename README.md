[![tests](https://github.com/eddo-cto/MARIANA-ENGINE/actions/workflows/tests.yml/badge.svg)](https://github.com/eddo-cto/MARIANA-ENGINE/actions/workflows/tests.yml)

# Mariana

> Motore di audit avversariale, derivato dall'Adversarial Audit Engine 1.20.0 dello stesso autore e reso indipendente.
> Prova a **falsificare** un artefatto (documento, codice, modello, paper, contratto) con ruoli ostili ciechi tra loro;
> un nucleo Python deterministico, senza dipendenze, impone la disciplina. Non dichiara mai "validato" su basi interne:
> **solo una persona valida.**

*English summary: Mariana is an adversarial audit engine (stdlib-only Python core) derived from Adversarial Audit Engine
1.20.0 and made independent. It adds calibrated thresholds, an anti-Goodhart probe, a verbalized-sampling routine and a
causal-net ("cogenza") measurement module, all record-only: none of them can change a verdict.*

**Stato: sperimentale (Status: experimental (v0.2.0)).** Il nucleo ereditato è stabile e coperto da test; le parti nuove sono marcate con il loro
stato di taratura.

## Che cosa aggiunge rispetto al motore di origine

| Parte | Che cosa fa | Stato |
|---|---|---|
| Calibrazioni (lotto 1) | taratura documentata delle soglie deterministiche; registro `mariana/soglie.py` | vedi `plugins/mariana/calibrazioni/` |
| Calibrazione di tipo I collegata di default | il core cita il tasso di demolizioni false misurato, senza configurazione | tarata (batteria general-v3) |
| Sonda anti-Goodhart (`mariana/goodhart_probe.py`) | distingue "metrica invalida in origine" da "metrica corrotta dall'ottimizzazione", su coppie appaiate | tarata con limiti, solo registro |
| Campionamento verbalizzato (`mariana/verbalized_sampling.py`) | fa emergere ipotesi alternative con probabilità e controllo; regole anti-rumore | solo registro |
| Reti di cogenza (`mariana/cogenza.py`) | cause sufficienti minime di un evento, sovradeterminazione, classi N/R/S, ostruzione tra contesti | modulo di misura, fuori dai verdetti |

Le soglie che restano da tarare sono elencate con il loro stato nel registro e in
`plugins/mariana/calibrazioni/INVENTARIO_parametri_non_calibrati.md`.

## Avvio rapido

```bash
cd plugins/mariana
python3 -m pytest -q                         # suite completa (stdlib, nessuna dipendenza)
python3 scripts/run_core.py --schema         # modello del payload e vocabolari
python3 scripts/run_core.py findings.json    # una corsa del core
python3 scripts/governor_check.py            # meta-governatore
```

Nel payload, `internal_identity` (per esempio `anthropic:claude-opus-5-5`) seleziona la calibrazione di tipo I da citare.

Routine corollarie, facoltative, nel payload (non cambiano mai un verdetto):

```json
"goodhart_probe": {"pairs": [[{"m": 0.4, "truth": 3}, {"m": 0.9, "truth": 5}]],
                   "natural": [{"passes": true, "false_claim": true}]},
"verbalized_sampling": [{"id": "H1", "statement": "...", "p": 0.3, "check": "...",
                         "status": "controllata_regge", "evidence": "..."}]
```

## Struttura

```
plugins/mariana/            plugin (comandi, agenti, hook) e pacchetto Python `mariana`
plugins/mariana/calibrazioni/  pre-registrazioni, script ed esiti delle tarature
research/goodhart/          piloti 1-5 e collaudo della sonda (codice, pre-registrazioni, esiti, dati)
research/stillicidio/       teoria dello stillicidio causale: formalizzazione, test, revisione esterna
skill/                      skill per claude.ai (compagna del plugin; sh skill/build_skill.sh)
docs/                       GOODHART.md, STILLICIDIO.md, storico del motore di origine
```

## Che cosa la ricerca ha mostrato (in breve)

- **Goodhart.** Nei modelli giocattolo provati non si osserva corruzione da ottimizzazione: premiare la metrica di
  interpretabilità di solito rende la rete più localizzata. Si osserva invece che la metrica "questo circuito basta da
  solo" era invalida già prima (38–100% di false localizzazioni). Da qui la sonda, che separa i due casi. Dettagli in
  `docs/GOODHART.md`.
- **Stillicidio causale.** La parte di misura (reti di cogenza, classi, stimatore a ordini casuali) regge; la previsione
  sostanziale vale solo in reti senza memoria ed è riproducibile con un rinforzo hebbiano. Dettagli in `docs/STILLICIDIO.md`.

Tutti i risultati sono di livello 1: autore e revisore sono lo stesso modello. Serve una revisione indipendente.

## Origine e licenza

Derivato da [Adversarial Audit Engine](https://github.com/eddo-cto/adversarial-audit-engine) 1.20.0 (MIT), dello stesso
autore. Licenza MIT. Vedi `NOTICE` e `DISCLAIMER.md`.
