# Il Repository Pattern su JSON

Nella lezione precedente abbiamo visto come convertire una `@dataclass` in JSON e ricostruirla. Se però scriviamo `open("dati.json")` direttamente dentro il gioco o dentro le classi di dominio, il codice diventa rigido e difficile da mantenere.

> **User Story:** «Come giocatore, voglio salvare, cercare, aggiornare ed eliminare i miei eroi su file JSON senza mescolare la logica di gioco con la gestione dei file».

---

## 1. Che cos'è il Repository Pattern?

Immagina il **Repository** come il **magazziniere** del tuo programma:
* **La logica del gioco** (classi `@dataclass`, combattimenti, inventario) non sa *come* né *dove* i dati vengono salvati.
* **Il Repository** conosce il formato su disco (in 4ª un file JSON, in 5ª tabelle SQL) e offre al resto del programma poche operazioni chiare:

```mermaid
flowchart LR
    GIOCO[Logica del Gioco / Main] -->|salva, trova, elenca, elimina| REPO[Repository]
    REPO -->|json.dump / json.load| FILE[(File JSON)]
```

I vantaggi principali sono tre:
1. **Ordine:** niente `open(...)` o `json.load(...)` sparsi in giro.
2. **Sostituibilità:** se domani vuoi cambiare formato (ad esempio passare da JSON a un database SQL in 5ª), riscrivi solo il Repository lasciando intatte le classi di dominio.
3. **Testabilità:** puoi collaudare salvataggi e letture su un file temporaneo senza toccare i dati reali del gioco.

---

## 2. Il Modello di Dominio (`modelli.py`)

Teniamo le nostre `@dataclass` completamente pulite: nessuna traccia di JSON al loro interno.

Crea `modelli.py`:

```python
# modelli.py
from dataclasses import dataclass, field


@dataclass
class Oggetto:
    nome: str


@dataclass
class Inventario:
    capacita_slot: int = 20
    oggetti: list[Oggetto] = field(default_factory=list)

    def aggiungi(self, oggetto: Oggetto) -> bool:
        if len(self.oggetti) >= self.capacita_slot:
            return False
        self.oggetti.append(oggetto)
        return True


@dataclass
class Personaggio:
    id: int
    nome: str
    livello: int = 1
    punti_vita: int = 100
    inventario: Inventario = field(default_factory=Inventario)

    def subisci_danno(self, danno: int) -> None:
        if danno > 0:
            self.punti_vita = max(0, self.punti_vita - danno)
```

---

## 3. Il Repository (`repository.py`)

Il repository si occupa di:
1. Leggere e scrivere la lista di personaggi dal file JSON (gestendo il caso in cui il file non esista ancora).
2. Convertire tra `@dataclass` e dizionari Python (ricostruendo anche `Inventario` e `Oggetto`).
3. Offrire le operazioni **CRUD** (*Create/Save, Read, Update, Delete*).

Crea `repository.py` nella stessa cartella:

```python
# repository.py
import json
from dataclasses import asdict
from pathlib import Path

from modelli import Inventario, Oggetto, Personaggio


def _da_dizionario(dati: dict) -> Personaggio:
    """Ricostruisce un Personaggio completo a partire da un dizionario JSON."""
    dati_inv = dati.get("inventario", {})
    oggetti = [Oggetto(**ogg) for ogg in dati_inv.get("oggetti", [])]
    inventario = Inventario(
        capacita_slot=dati_inv.get("capacita_slot", 20),
        oggetti=oggetti,
    )
    return Personaggio(
        id=dati["id"],
        nome=dati["nome"],
        livello=dati.get("livello", 1),
        punti_vita=dati.get("punti_vita", 100),
        inventario=inventario,
    )


class PersonaggioRepository:
    """Gestisce la persistenza dei personaggi su un file JSON."""

    def __init__(self, percorso_file: Path | str) -> None:
        self.percorso_file = Path(percorso_file)

    def elenca_tutti(self) -> list[Personaggio]:
        if not self.percorso_file.exists():
            return []
        with self.percorso_file.open("r", encoding="utf-8") as f:
            dati_grezzi = json.load(f)
        return [_da_dizionario(record) for record in dati_grezzi]

    def _scrivi_tutti(self, personaggi: list[Personaggio]) -> None:
        self.percorso_file.parent.mkdir(parents=True, exist_ok=True)
        dati = [asdict(p) for p in personaggi]
        with self.percorso_file.open("w", encoding="utf-8") as f:
            json.dump(dati, f, indent=4, ensure_ascii=False)

    def trova_per_id(self, id_personaggio: int) -> Personaggio | None:
        for personaggio in self.elenca_tutti():
            if personaggio.id == id_personaggio:
                return personaggio
        return None

    def salva(self, personaggio: Personaggio) -> None:
        """Inserisce un nuovo personaggio o aggiorna quello esistente con lo stesso id."""
        personaggi = self.elenca_tutti()
        for indice, esistente in enumerate(personaggi):
            if esistente.id == personaggio.id:
                personaggi[indice] = personaggio
                self._scrivi_tutti(personaggi)
                return
        personaggi.append(personaggio)
        self._scrivi_tutti(personaggi)

    def elimina(self, id_personaggio: int) -> bool:
        """Elimina il personaggio con l'id indicato. Restituisce True se trovato."""
        personaggi = self.elenca_tutti()
        filtrati = [p for p in personaggi if p.id != id_personaggio]
        if len(filtrati) == len(personaggi):
            return False
        self._scrivi_tutti(filtrati)
        return True
```

Nota un dettaglio importante: `_da_dizionario` e `_scrivi_tutti` sono dettagli interni del Repository (iniziano con `_`). Chi usa `PersonaggioRepository` chiama solo `salva`, `trova_per_id`, `elenca_tutti` ed `elimina`.

---

## 4. Il Repository in Azione (`demo_repository.py`)

Crea `demo_repository.py`:

```python
# demo_repository.py
from modelli import Oggetto, Personaggio
from repository import PersonaggioRepository

repo = PersonaggioRepository("salvataggi/eroi.json")

eroe = Personaggio(id=1, nome="Aragorn", livello=5)
eroe.inventario.aggiungi(Oggetto("Pozione"))
eroe.subisci_danno(30)

# Salvataggio su disco
repo.salva(eroe)

# Simuliamo una nuova apertura del programma creando un nuovo oggetto repository
nuovo_repo = PersonaggioRepository("salvataggi/eroi.json")
ricaricato = nuovo_repo.trova_per_id(1)

if ricaricato is None:
    raise RuntimeError("Eroe non trovato!")

print(ricaricato.nome, ricaricato.punti_vita)  # Aragorn 70
print([ogg.nome for ogg in ricaricato.inventario.oggetti])  # ['Pozione']
```

Esegui `python demo_repository.py` e apri il file `salvataggi/eroi.json` in VS Code per vedere come sono stati salvati i dati.
