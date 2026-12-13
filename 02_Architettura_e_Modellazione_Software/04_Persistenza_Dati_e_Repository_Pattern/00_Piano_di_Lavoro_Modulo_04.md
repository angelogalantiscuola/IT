# Piano di Lavoro: Modulo 04 - Persistenza dei Dati e Repository Pattern

## 1. Obiettivi di Apprendimento

### Prerequisiti
- Moduli da 01 a 03: classi, `@dataclass`, ereditarietà, relazioni 1:1, 1:N e N:N, e Pytest.
- Nozioni base di JSON, gestione dei file e `pytest`, già affrontate nei fondamenti.
- Non è richiesta la conoscenza di SQL o di un database relazionale: il loro studio sistematico è previsto nel percorso di 5ª.

### Competenze in Uscita
Al termine del modulo lo studente sarà in grado di:
- Spiegare la differenza tra dati in memoria (RAM) e dati persistenti su disco.
- Serializzare e deserializzare `@dataclass` (singole e con oggetti collegati) in formato **JSON**.
- Applicare il **Repository Pattern** per separare la logica di dominio dai dettagli di salvataggio e caricamento su file.
- Implementare operazioni CRUD essenziali (salva, trova, elenca, elimina) su un archivio JSON mantenendo pulite le classi di dominio.
- Verificare la persistenza e i casi limite (riapertura, file mancante, aggiornamento) con **Pytest** e `tmp_path`.

## 2. Percorso

1. [Mappa concettuale](01_Mappa_Concettuale_Modulo_04.md).
2. [Dalla RAM al disco: JSON](02_Dalla_RAM_al_Disco_Persistenza_JSON.md): serializzazione con `asdict` e ricostruzione degli oggetti collegati.
3. [Il Repository Pattern su JSON](03_Il_Repository_Pattern_su_JSON.md): separare il dominio dall'accesso ai dati (CRUD su file JSON).
4. [Repository e test con Pytest](04_Repository_e_Test_Pytest.md): collaudo della persistenza con `tmp_path` e fixture.

Le lezioni 03 e 04 sviluppano **lo stesso esempio**: seguile in ordine e conserva i file creati. Tempo indicativo: **4–6 ore**, da adattare alla classe.

## 3. Valutazione

- Salvare e ricaricare un'entità `@dataclass` con oggetti collegati in JSON senza perdere i dati né i comportamenti della classe.
- Organizzare le operazioni di lettura e scrittura in un file Repository separato dalle classi di dominio.
- Scrivere test con `pytest` (`tmp_path`) che verifichino salvataggio, lettura dopo riapertura, aggiornamento, eliminazione e gestione del file inesistente.

## 4. Collegamento con il Progetto Finale e con la 5ª

- **Progetto Finale di 4ª (Modulo 05):** applica direttamente `@dataclass`, relazioni e persistenza JSON al sistema RPG completo.
- **Ponte verso la 5ª:** in 5ª gli studenti studieranno prima il modello relazionale e **SQL**; ritroveranno poi lo stesso **Repository Pattern** in Flask sostituendo il file JSON con query SQL parametrizzate (e solo eventualmente, come approfondimento finale, con un ORM).
