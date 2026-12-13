# Dalla RAM al Disco: La Serializzazione in JSON

Finora i nostri eroi vivevano nella memoria del programma. Quando il processo termina, gli oggetti in RAM non sono più disponibili: come riprendere la partita?

> **User Story:** «Come giocatore, voglio salvare il mio eroe e ricaricarlo dopo aver chiuso il programma».

La **persistenza** conserva i dati oltre la vita del processo. Cominciamo con un file JSON, usando una dataclass semplice come quelle dei moduli precedenti.

```mermaid
flowchart LR
    OGGETTO[Personaggio in RAM] -->|asdict| DIZIONARIO[Dizionario Python]
    DIZIONARIO -->|json.dump| FILE[File JSON]
    FILE -->|json.load| LETTO[Dizionario Python]
    LETTO -->|costruttore| RICOSTRUITO[Nuovo Personaggio in RAM]
```

---

## 1. Salvare e ricaricare un personaggio

Crea `salvataggio_json.py` ed eseguilo con `python salvataggio_json.py`:

```python
import json
from dataclasses import asdict, dataclass


@dataclass
class Personaggio:
    id: int
    nome: str
    livello: int = 1
    punti_vita: int = 100

    def subisci_danno(self, danno: int) -> None:
        if danno > 0:
            self.punti_vita = max(0, self.punti_vita - danno)


eroe = Personaggio(id=1, nome="Aragorn", livello=5, punti_vita=80)

with open("salvataggio_eroe.json", "w", encoding="utf-8") as file:
    json.dump(asdict(eroe), file, indent=4, ensure_ascii=False)

with open("salvataggio_eroe.json", "r", encoding="utf-8") as file:
    dati = json.load(file)

eroe_ricaricato = Personaggio(**dati)
eroe_ricaricato.subisci_danno(20)
print(eroe_ricaricato.nome, eroe_ricaricato.punti_vita)  # Aragorn 60
```

`asdict` converte la dataclass in un dizionario; `json.dump` scrive i dati, non i metodi. `json.load` restituisce un dizionario e `Personaggio(**dati)` crea un **nuovo** oggetto con i comportamenti della classe. La modalità `w` sovrascrive il file precedente.

L'operatore `**` passa le coppie del dizionario come argomenti con nome: ad esempio `{"id": 1, "nome": "Aragorn"}` diventa `Personaggio(id=1, nome="Aragorn")`, con i valori predefiniti per i campi non specificati.

---

## 2. E con oggetti collegati?

Nel gioco un personaggio può avere un inventario con più oggetti. Vediamo cosa succede quando salviamo anche questi dati.

Crea un nuovo file `inventario_json.py`:

```python
import json
from dataclasses import asdict, dataclass


@dataclass
class Oggetto:
    nome: str


@dataclass
class Inventario:
    oggetti: list[Oggetto]


@dataclass
class Personaggio:
    nome: str
    inventario: Inventario


eroe = Personaggio("Aragorn", Inventario([Oggetto("Pozione")]))

with open("inventario.json", "w", encoding="utf-8") as file:
    json.dump(asdict(eroe), file, indent=4, ensure_ascii=False)

with open("inventario.json", "r", encoding="utf-8") as file:
    dati = json.load(file)

print(dati)
# {'nome': 'Aragorn', 'inventario': {'oggetti': [{'nome': 'Pozione'}]}}

# Questo ricostruisce il Personaggio, ma non il suo Inventario.
eroe_incompleto = Personaggio(**dati)
print(type(eroe_incompleto.inventario))  # <class 'dict'>

# Ricostruiamo prima gli oggetti interni, poi quelli che li contengono.
dati_inventario = dati["inventario"]
oggetti = [Oggetto(**dati_oggetto) for dati_oggetto in dati_inventario["oggetti"]]
inventario = Inventario(oggetti=oggetti)
eroe_ricaricato = Personaggio(nome=dati["nome"], inventario=inventario)
print(eroe_ricaricato.inventario.oggetti[0].nome)  # Pozione
```

Esegui `python inventario_json.py` e osserva anche il file `inventario.json`. `asdict` converte le dataclass annidate in dizionari; `json.load` legge dizionari e liste, senza conoscere le nostre classi. L'annotazione `inventario: Inventario` descrive il tipo previsto, ma il costruttore non converte automaticamente il dizionario in un `Inventario`.

Per questo, nel nostro esempio, ricostruiamo dal basso verso l'alto: **Oggetto → Inventario → Personaggio**. Esistono anche librerie che aiutano a fare queste conversioni, ma non è `json.load` a farle.

Nel modulo sulle relazioni 1:1 abbiamo anche visto un collegamento reciproco: il personaggio conosce l'inventario e l'inventario conosce il personaggio. Quello è un **ciclo**: `asdict` non riesce a convertirlo direttamente perché continuerebbe a seguire i riferimenti dall'uno all'altro. L'esempio qui sopra non ha quel riferimento inverso. Per salvare un ciclo dobbiamo scegliere una rappresentazione diversa, per esempio conservare un identificatore invece di annidare di nuovo l'intero oggetto.

---

## 3. Verso il Repository Pattern (e oltre il JSON)

Un file JSON è perfetto per salvare configurazioni, piccoli archivi e partite locali come quelle del nostro RPG. Quando però il codice cresce, non vogliamo spargere `open(...)` e `json.dump(...)` dentro le classi di gioco o nel `main`.

Nella prossima lezione vedremo il **Repository Pattern**: un modulo dedicato che fa da "magazziniere" tra il gioco e il file JSON. In 5ª, quando studierai i database relazionali e il linguaggio **SQL**, vedrai che lo stesso Repository potrà salvare su SQLite o PostgreSQL senza dover riscrivere la logica dell'applicazione.
