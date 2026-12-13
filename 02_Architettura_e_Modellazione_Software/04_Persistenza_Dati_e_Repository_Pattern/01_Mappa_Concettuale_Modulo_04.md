# Mappa Concettuale: Persistenza JSON e Repository Pattern

```mermaid
flowchart LR
    RAM[Dataclass in RAM] -->|asdict| JSON[Serializzazione JSON su disco]
    JSON -->|json.load + ricostruzione| RAM
    APP[Logica del gioco] --> REPO[Repository: il 'magazziniere' dei dati]
    REPO -->|oggi in 4ª| FILE[(File JSON)]
    REPO -.->|in 5ª con SQL| DB[(Database SQLite / PostgreSQL)]
    TEST[Pytest con tmp_path] --> REPO
```

Le classi di dominio (`@dataclass`) descrivono **che cosa fanno** gli oggetti del programma; il **Repository** si occupa di **come e dove** vengono salvati e riletti. Oggi usiamo file JSON; in 5ª, imparato l'SQL, cambieremo solo l'interno del Repository mantenendo intatta l'architettura.
