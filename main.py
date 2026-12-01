"""
Licencia: Apache
Organización: UNIR

Script de consola para cargar palabras desde un archivo de texto,
eliminar duplicados de forma opcional y mostrarlas ordenadas.
"""

from pathlib import Path
import sys
from typing import Iterable

# Valores por defecto cuando no se pasan argumentos por línea de comandos
DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False
DEFAULT_WORDS = ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]


def sort_items(items: Iterable[str], ascending: bool = True) -> list[str]:
    """Ordena un iterable de cadenas y devuelve una nueva lista."""
    # Evita tratar un string o bytes como iterable de caracteres individuales
    # o aceptar objetos no iterables (como un int o None).
    if isinstance(items, (str, bytes)) or not isinstance(items, Iterable):
        raise TypeError(f"No se puede ordenar {type(items).__name__}")

    # sorted() siempre retorna una lista; reverse invierte el sentido si ascending es False.
    return sorted(items, reverse=not ascending)


def remove_duplicates(items: Iterable[str]) -> list[str]:
    """Elimina elementos duplicados conservando el orden de aparición."""
    # dict.fromkeys() mantiene el orden de inserción (Python 3.7+) de forma más
    # predecible que convertir directamente a set y luego a list.
    return list(dict.fromkeys(items))


def load_words(
    filepath: Path, fallback: list[str] | None = None
) -> tuple[list[str], bool]:
    """Lee líneas no vacías de un archivo UTF-8.

    Devuelve la lista de palabras y un indicador de si se usó el respaldo
    porque el fichero no existía.
    """
    if not filepath.is_file():
        # Se devuelve una copia para evitar mutar la lista original por accidente.
        return (list(fallback) if fallback is not None else []), True

    # utf-8-sig acepta tanto UTF-8 sin BOM como con BOM (Notepad, PowerShell),
    # evitando que el BOM acabe formando parte de la primera palabra.
    with filepath.open("r", encoding="utf-8-sig") as file:
        # Limpia espacios/saltos de línea e ignora líneas que queden vacías.
        return [line.strip() for line in file if line.strip()], False


def parse_args(argv: list[str]) -> tuple[str, bool]:
    """Interpreta y valida los argumentos de la línea de comandos: [fichero] [yes|no]."""
    # argv[0] es el nombre del script; longitud 1 significa que no se pasaron argumentos.
    if len(argv) == 1:
        return DEFAULT_FILENAME, DEFAULT_DUPLICATES

    # Se esperan exactamente dos argumentos adicionales: nombre de archivo y bandera de duplicados.
    if len(argv) == 3:
        filename = argv[1]
        flag = argv[2].strip().lower()

        if flag in {"yes", "true", "1", "si", "sí"}:
            remove_dups = True
        elif flag in {"no", "false", "0"}:
            remove_dups = False
        else:
            raise ValueError(
                f"Valor no válido para duplicados: '{argv[2]}'. Use 'yes' o 'no'."
            )

        return filename, remove_dups

    # Cualquier otra cantidad de argumentos se considera inválida.
    raise ValueError(
        "Uso: python script.py [fichero] [yes|no]\n"
        "Sin argumentos usa los valores por defecto."
    )


def main(argv: list[str] | None = None) -> int:
    """Flujo principal del programa.

    Retorna 0 si finaliza bien, 1 ante error de argumentos y 2 si el fichero
    indicado no existe y se usan las palabras por defecto.
    """
    # Permite inyectar argumentos en pruebas unitarias; si es None, toma sys.argv.
    args = sys.argv if argv is None else argv

    try:
        filename, deduplicate = parse_args(args)
    except ValueError as exc:
        # Los mensajes de error de CLI van a stderr para mantener limpia la salida estándar.
        print(exc, file=sys.stderr)
        return 1

    filepath = Path(filename)
    print(f"Se leerán las palabras del fichero {filepath}")
    words, used_fallback = load_words(filepath, fallback=DEFAULT_WORDS)

    if used_fallback:
        # Un aviso en stderr y un código distinto permiten detectar rutas erróneas
        # en scripts o en integración continua sin romper la ejecución.
        print(
            f"El fichero {filepath} no existe. Se usarán palabras por defecto.",
            file=sys.stderr,
        )

    if deduplicate:
        words = remove_duplicates(words)

    print(sort_items(words, ascending=True))
    return 2 if used_fallback else 0


if __name__ == "__main__":
    # Pasa el código de retorno de main() al sistema operativo al salir.
    raise SystemExit(main())
