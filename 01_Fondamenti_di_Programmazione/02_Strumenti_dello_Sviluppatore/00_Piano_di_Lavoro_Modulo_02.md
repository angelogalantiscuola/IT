# Piano di Lavoro: Modulo 02 - Strumenti dello Sviluppatore & Metodo AI

## 1. Obiettivi di Apprendimento

### Prerequisiti
- Modulo 01 completato (concetti di variabili, flusso, liste di base).

### Competenze in Uscita
Al termine di questo modulo, lo studente sarà in grado di:
- Utilizzare la shell testuale (**Bash su Linux/WSL**) per le operazioni essenziali su file e cartelle.
- Gestire il controllo di versione con **Git e GitHub** (clone, stage, commit, push, pull) tramite l'interfaccia grafica di VS Code.
- Configurare l'ambiente di sviluppo in **Visual Studio Code**.
- Comprendere il ruolo di linter e formatter e usare **Ruff** per garantire la qualità e la formattazione automatica del codice.
- **Metodologia AI:** Adottare il ruolo di "Pilota" responsabile rispetto all'assistente IA ("Copilota"), formulando richieste precise e applicando il metodo del **Detective del Codice** (Code Review prima dell'esecuzione).
- Organizzare il codice in **moduli** e **package**, installare librerie con **`pip`** e gestire l'ambiente isolato con **`venv`**.

---

## 2. Contenuti Teorici e Metodologici

- **Lezione 01:** `01_Mappa_Concettuale_Strumenti.md`
  - Panoramica visiva degli strumenti e del flusso di lavoro dello sviluppatore.
- **Lezione 02:** `02_La_Shell_e_i_Comandi_Bash.md`
  - Interfaccia a riga di comando: navigazione, creazione, spostamento ed eliminazione di file/directory.
- **Lezione 03:** `03_Controllo_di_Versione_con_Git.md`
  - Il repository come macchina del tempo: salvataggi locali (commit) e sincronizzazione remota (GitHub).
- **Lezione 04:** `04_Ambiente_di_Sviluppo_con_VSCode.md`
  - Uso dell'IDE, terminale integrato, estensioni e integrazione con WSL e SSH.
- **Lezione 05:** `05_Qualita_del_Codice_Linter_e_Formatter.md`
  - Pulizia e stile del codice in tempo reale con Ruff.
- **Lezione 06:** `06_Metodologia_AI_e_Detective.md`
  - L'IA come amplificatore del pensiero: specificare contratti, individuare allucinazioni e fare Code Review attiva.
- **Lezione 07:** `07_Moduli_Package_Pip_e_Virtualenv.md`
  - Organizzazione in moduli e package (`__init__.py`), installazione pacchetti con `pip` e ambienti virtuali `venv`.

---

## 3. Metodologie di Valutazione
- Verifica della corretta esecuzione delle operazioni su shell e del workflow Git (creazione repo, commit con messaggi descrittivi, push).
- Osservazione dell'autonomia nell'uso di VS Code con formattazione automatica (Ruff).
- Esercizio di Code Review: dato uno snippet di codice generato da un'IA contenente un tranello logico, individuare l'errore e spiegarlo prima di eseguirlo.
- Creazione e attivazione corretta di un ambiente virtuale `venv` con installazione di pacchetti via `pip`.