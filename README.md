# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

El script requiere Python 3.10 o una versión posterior.

### Uso básico

Desde la raíz del repositorio:

```bash
python main.py
```

Sin argumentos, el programa usa `words.txt` y conserva los elementos duplicados.

Para indicar el fichero y el comportamiento de los duplicados:

```bash
python main.py <fichero> <dup>
```

- `<fichero>`: ruta al fichero de palabras, una por línea.
- `<dup>`: `yes` para eliminar palabras duplicadas o `no` para conservarlas.

Ejemplos:

```bash
python main.py words.txt yes
python main.py words.txt no
python main.py palabras.txt yes
```

En Windows puede usarse `py` en lugar de `python`:

```powershell
py main.py words.txt yes
```

La bandera de duplicados también acepta los valores `true`, `1`, `si` y `sí` para eliminarlos, y `false` o `0` para conservarlos. Si no se encuentra el fichero, el programa avisa por la salida de error, utiliza las palabras predeterminadas y devuelve el código de salida `2`.

El programa lee el contenido con codificación UTF-8 —admitiendo también ficheros con BOM—, ignora las líneas vacías y muestra al final la lista ordenada alfabéticamente.

### Ejecución con Make

En Linux o macOS puedes ejecutar la configuración existente de Docker:

```bash
make run
```

Esta ruta monta el directorio actual en el contenedor y ejecuta `main.py words.txt yes`.
