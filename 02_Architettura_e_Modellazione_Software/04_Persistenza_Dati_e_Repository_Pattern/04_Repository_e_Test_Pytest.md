# Repository e Test con Pytest: Verificare la Persistenza

Un programma che salva su file può fallire in modi sottili: dimenticare di salvare una modifica, perdere gli oggetti annidati nell'inventario o andare in errore se il file non esiste ancora. Con **Pytest** possiamo verificare tutto questo in automatico.

> **User Story:** «Come sviluppatore, voglio una suite di test automatici che garantisca che salvataggio, lettura, aggiornamento ed eliminazione funzionino senza sporcare i file reali del gioco».

---

## 1. Isolare i Test con `tmp_path` e `@pytest.fixture`

I test non devono mai leggere o sovrascrivere i salvataggi reali (`salvataggi/eroi.json`).
Pytest fornisce automaticamente la fixture `tmp_path`, che crea una **cartella temporanea nuova e vuota** per ogni singolo test.

Per evitare di ripetere la creazione del `PersonaggioRepository` in ogni funzione di test, definiamo una nostra **fixture** con `@pytest.fixture`: Pytest la esegue prima di ogni test che la richiede come parametro.

---

## 2. La Suite di Test (`test_repository.py`)

Nella stessa cartella di `modelli.py` e `repository.py`, crea `test_repository.py`:

```python
# test_repository.py
import pytest

from modelli import Oggetto, Personaggio
from repository import PersonaggioRepository


@pytest.fixture
def repo(tmp_path):
    """Restituisce un repository che salva in un file JSON temporaneo."""
    return PersonaggioRepository(tmp_path / "eroi_test.json")


def test_archivio_vuoto_se_file_non_esiste(repo):
    assert repo.elenca_tutti() == []
    assert repo.trova_per_id(1) is None


def test_salvataggio_e_ricaricamento_con_oggetti(tmp_path):
    file_json = tmp_path / "eroi_test.json"
    repo_scrittura = PersonaggioRepository(file_json)

    eroe = Personaggio(id=1, nome="Conan", livello=3)
    eroe.inventario.aggiungi(Oggetto("Spada"))
    eroe.subisci_danno(30)
    repo_scrittura.salva(eroe)

    # Creiamo una nuova istanza del repository sullo stesso file per simulare il riavvio
    repo_lettura = PersonaggioRepository(file_json)
    ricaricato = repo_lettura.trova_per_id(1)

    assert ricaricato is not None
    assert ricaricato.nome == "Conan"
    assert ricaricato.punti_vita == 70
    assert [ogg.nome for ogg in ricaricato.inventario.oggetti] == ["Spada"]


def test_aggiornamento_personaggio_esistente(repo):
    eroe = Personaggio(id=1, nome="Merlino", punti_vita=100)
    repo.salva(eroe)

    eroe.subisci_danno(40)
    repo.salva(eroe)

    tutti = repo.elenca_tutti()
    assert len(tutti) == 1
    assert tutti[0].punti_vita == 60


def test_eliminazione_personaggio(repo):
    repo.salva(Personaggio(id=1, nome="Aragorn"))
    repo.salva(Personaggio(id=2, nome="Legolas"))

    eliminato = repo.elimina(1)

    assert eliminato is True
    assert repo.trova_per_id(1) is None
    assert [p.nome for p in repo.elenca_tutti()] == ["Legolas"]


def test_eliminazione_id_inesistente_restituisce_false(repo):
    assert repo.elimina(999) is False
```

---

## 3. Esecuzione e Verifica

Esegui i test dal terminale nella cartella di lavoro:

```bash
python -m pytest -v test_repository.py
```

Cosa controllano questi test?
* **Assenza del file:** se il JSON non esiste ancora, il repository restituisce `[]` o `None` invece di sollevare `FileNotFoundError`.
* **Riapertura reale:** usando due istanze distinte (`repo_scrittura` e `repo_lettura`) sullo stesso `file_json`, dimostriamo che i dati arrivano davvero dal disco e non dalla memoria.
* **Idempotenza dell'aggiornamento:** salvare di nuovo lo stesso `id` aggiorna il record anziché duplicarlo.
* **Cancellazione selettiva e casi limite:** eliminare un id rimuove solo quel personaggio, ed eliminare un id inesistente restituisce `False` in modo pulito.

---

## 4. Ponte verso il Modulo 05 e verso la 5ª

Nel **Modulo 05 (Progetto Finale)** applicherai esattamente questo approccio al sistema RPG completo, estendendolo anche all'ereditarietà (`Guerriero`) e alle altre entità del progetto.

In **5ª**, dopo aver studiato il modello relazionale e il linguaggio **SQL**, ritroverai questo stesso schema: cambierà soltanto l'implementazione interna del Repository (query SQL su SQLite o PostgreSQL al posto di `json.dump`/`json.load`), mentre il resto dell'applicazione continuerà a funzionare allo stesso modo.
