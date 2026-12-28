Esegui un audit completo con il motore Mariana sul pacchetto /home/claude/stab1/input/pacchetto.md (tre documenti
riuniti), seguendo ESATTAMENTE le istruzioni di /home/claude/mariana-engine/skill/SKILL.md, con il nucleo del repository:
SK=/home/claude/mariana-engine/plugins/mariana (non clonare, non aggiornare, non modificare nessun file del repository).
Regole di questa prova:
- Lavora SOLO in CARTELLA_CORSA (creala); MARIANA_OUT=CARTELLA_CORSA/out, MARIANA_REGISTRY=CARTELLA_CORSA/out/RUN_REGISTRY.jsonl.
- Non usare il web: l'oracolo lavora solo sul testo del pacchetto e sulle conoscenze dichiarate come tali (H9). Livello di
  indipendenza 1: external_auditor not_applicable.
- Non leggere altro in /home/claude oltre al pacchetto, allo SKILL.md e ai file del nucleo SK (agenti, comandi, schema).
- Esegui i ruoli ostili separatamente (prima il verificatore, poi il propagatore senza guardare i rilievi del verificatore),
  poi componi findings.json, poi UNA sola invocazione del nucleo, poi il governor.
- Salva in CARTELLA_CORSA: findings.json, il ledger prodotto dal nucleo, l'uscita del governor (governor.txt).
Rispondi con: stato di completamento, conteggio dei verdetti, flag principali. Non elencare i rilievi.
