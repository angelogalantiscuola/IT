# Mappa Concettuale: Dati, Funzioni, Contratti e File

```mermaid
flowchart LR
    subgraph S1 [1. Strutture Dati]
        direction TB
        DICT[Dizionari chiave-valore] --> LST[Liste di Dizionari]
        LST --> MUT[Mutabilità & Copie sicure]
    end

    subgraph S2 [2. Contratti e Scomposizione]
        direction TB
        SIGN[Firme, Type Hints & Docstring] --> TOPDOWN[Scomposizione a 3 Strati]
        TOPDOWN --> EXC[Gestione Errori: try/except]
    end

    subgraph S3 [3. Persistenza]
        direction TB
        FILES[Persistenza su JSON & CSV]
    end

    S1 --> S2 --> S3
```