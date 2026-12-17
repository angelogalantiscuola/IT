# Mappa Concettuale: Strumenti dello Sviluppatore

```mermaid
flowchart LR
    subgraph S1 [1. Ambiente e Versioning]
        direction TB
        BASH[Shell Bash su WSL] --> VSC[Editor VS Code]
        VSC --> GIT[Git & GitHub: Commit e Push]
    end

    subgraph S2 [2. Qualità Automatica]
        direction TB
        RUFF[Ruff Linter: correzione errori] --> STYLE[Ruff Formatter: stile on-save]
    end

    subgraph S3 [3. Ecosistema Python]
        direction TB
        PKG[Moduli e Package __init__.py] --> VENV[Pacchetti: Pip & Ambiente venv]
    end

    S1 --> S2 --> S3
```