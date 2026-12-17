import os
import subprocess


def clear_screen() -> None:
    """Pulisce il terminale sul sistema operativo corrente."""
    command = ["cmd", "/c", "cls"] if os.name == "nt" else ["clear"]
    subprocess.run(command, check=False)


def safe_int_input(
    prompt: str,
    minimum: int | None = None,
    maximum: int | None = None,
) -> int:
    """Richiede un numero intero valido entro gli eventuali limiti indicati."""
    while True:
        try:
            value: int = int(input(prompt))
        except ValueError:
            print("Inserisci un numero valido.")
            continue

        if minimum is not None and value < minimum:
            print(f"Il valore deve essere almeno {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"Il valore deve essere al massimo {maximum}.")
            continue
        return value


def print_section(title: str) -> None:
    """Stampa un titolo evidenziato da una cornice."""
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)


def print_progress(value: int, scale: int = 50) -> None:
    """Mostra una barra testuale che rappresenta i punti ottenuti."""
    bar_length: int = scale
    normalized: int = max(0, min(value, bar_length))
    bar: str = "#" * normalized + "-" * (bar_length - normalized)
    print(f"Progressione punti: [{bar}] {normalized}/{bar_length}")
