# 🎬 MoviePy: Edición de Video para Programadores
> "Deja de ser un simple mortal arrastrando bloques en una línea de tiempo. Empieza a renderizar con lógica."

Este repositorio contiene 4 implementaciones de **MoviePy** para automatizar la creación de subtítulos dinámicos. Mientras otros pierden horas en CapCut, nosotros escribimos un script y dejamos que la CPU haga el trabajo sucio.

---

## 🛠️ Configuración del Entorno

Un programador de verdad prepara su entorno antes de tirar la primera línea de código.

1.  **Instalar Dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Requisito del Sistema:**
    MoviePy requiere **ImageMagick** para el renderizado de texto. Asegúrate de tenerlo instalado y configurado en tu `PATH`.
    Tambien requiere **FFMPEG** para la edicion de video.

3.  **Estructura de Directorios:**
    Organiza tus recursos de la siguiente manera para que los scripts funcionen al primer intento:
    ```text
    .
    ├── res/
    │   ├── videos/   # Coloca aquí tus clips .mp4
    │   └── fonts/    # Coloca aquí tus fuentes .ttf o .otf
    ├── basic.py
    ├── splitted.py
    ├── word_2_word.py
    └── char_2_char.py
    ```

---

## 🚀 Guía de Ejecución

Hemos categorizado los ejemplos por nivel de complejidad lógica:

### 01. Nivel Básico: Texto Estático
El "Video basico" de la edición. Un texto fijo en una posición exacta.
```bash
python basic.py

### 02. Nivel Intermedio: Texto Dividido
El "Video con texto dividido" de la edición.
```bash
python splitted.py

### 03. Nivel Avanzado: Texto Palabra por Palabra
El "Video con texto palabra por palabra" de la edición.
```bash
python word_2_word.py

### 04. Nivel Experto: Texto Carácter por Carácter
El "Video con texto carácter por carácter" de la edición.
```bash
python char_2_char.py
