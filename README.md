<div align="center">
  <h1>whisper-transcribe</h1>
  <p>
    <strong>Offline audio transcription in Spanish, powered by faster-whisper.</strong>
  </p>
  <p>
    <a href="#features">Features</a> •
    <a href="#requirements">Requirements</a> •
    <a href="#installation">Installation</a> •
    <a href="#usage">Usage</a> •
    <a href="#options">Options</a> •
    <a href="#examples">Examples</a> •
    <a href="#español">Español</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/python-≥3.9-blue" alt="Python ≥3.9">
    <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
    <img src="https://img.shields.io/badge/platform-windows%20%7C%20macOS%20%7C%20linux-lightgrey" alt="Platform">
  </p>
</div>

A simple, cross-platform CLI tool that transcribes audio files to text using [faster-whisper](https://github.com/guillaumekln/faster-whisper). Everything runs **offline** on your own machine — no internet needed after the first model download, no API keys, no data sent anywhere.

Designed for Spanish by default, works in any Whisper-supported language.

---

## Features

- **100% offline** — no cloud, no API, no data leaves your computer
- **Progress bar** — shows real-time transcription progress without cluttering the terminal
- **Lightweight** — uses `int8` quantization on CPU, works on modest hardware
- **Multiple models** — from `tiny` (~75 MB) to `large-v3` (~3 GB), pick your speed/accuracy tradeoff
- **GPU support** — opt-in with `--gpu` for CUDA acceleration
- **Flexible output** — save to any path or directory; filename auto-generates from the source audio
- **Wide format support** — mp3, wav, m4a, ogg, flac, wma, aac, mp4, mkv, webm

## Requirements

- **Python 3.9 or later**
- **~1–4 GB disk space** (model files are cached on first run)
- **Optional:** NVIDIA GPU with CUDA 11.4+ (for `--gpu` mode)

## Installation

```bash
pip install whisper-transcribe
```

### From source

```bash
git clone https://github.com/Zamyr/whisper-transcribe-.git
cd whisper-transcribe
pip install .
```

> The model is downloaded automatically the first time you transcribe (you choose the size). Typical downloads: `tiny` ~75 MB, `base` ~140 MB, `small` ~460 MB.

## Usage

### Basic transcription

```bash
transcribe transcribe meeting.mp3
```

This transcribes `meeting.mp3` and saves the result as `meeting.txt` in the current directory. A progress bar shows real-time progress.

### Specify model

```bash
transcribe transcribe meeting.mp3 --model tiny
```

Smaller models are faster but less accurate. Larger models are slower but more precise.

### Save to a specific directory

```bash
transcribe transcribe meeting.mp3 --output-dir ~/Documents/Transcriptions
```

The filename is auto-generated from the audio file name.

### Save with a custom filename

```bash
transcribe transcribe meeting.mp3 --output "my_notes.txt"
```

### Use GPU

```bash
transcribe transcribe meeting.mp3 --gpu --model small
```

### See text in real-time

```bash
transcribe transcribe meeting.mp3 --verbose
```

### List available models

```bash
transcribe list-models
```

## Options

| Flag | Short | Description |
|------|-------|-------------|
| `--model` | `-m` | Model size: `tiny`, `base` (default), `small`, `medium`, `large`, `large-v2`, `large-v3` |
| `--output` | `-o` | Exact file path for the output `.txt` |
| `--output-dir` | `-d` | Directory for the output `.txt` (filename auto-generated) |
| `--verbose` | `-v` | Print transcribed text to the terminal in real-time |
| `--gpu` | | Enable CUDA GPU acceleration |
| `--help` | `-h` | Show help message |

## Examples

**Transcribe a meeting using the base model and save to Desktop:**

```bash
transcribe transcribe ~/Desktop/meeting.mp3 --output-dir ~/Desktop
```

**Quick draft with the tiny model:**

```bash
transcribe transcribe lecture.wav --model tiny
```

**Full accuracy with large model on GPU:**

```bash
transcribe transcribe interview.mp3 --model large-v3 --gpu --verbose
```

## Notes

- The first run downloads the chosen model to `~/.cache/huggingface/hub/`. This is a one-time download per model.
- The default language is **Spanish**. To transcribe in another language, modify `language="es"` in the source (or open an issue requesting a `--language` flag).
- CPU mode uses `int8` quantization for speed; GPU mode uses `float16`.

---

## Español

### whisper-transcribe

Herramienta de línea de comandos que transcribe audio a texto **offline** usando faster-whisper. Todo corre en tu propia máquina — sin internet, sin APIs, sin enviar datos a ningún lado.

### Requisitos

- Python 3.9 o superior
- ~1–4 GB de espacio en disco
- **Opcional:** GPU NVIDIA con CUDA 11.4+

### Instalación

```bash
pip install whisper-transcribe
```

O desde el código fuente:

```bash
git clone https://github.com/Zamyr/whisper-transcribe-.git
cd whisper-transcribe
pip install .
```

### Uso básico

```bash
transcribe transcribe reunion.mp3
```

Esto transcribe `reunion.mp3` y guarda el resultado como `reunion.txt`.

### Opciones principales

| Flag | Descripción |
|------|-------------|
| `--model, -m` | Modelo: `tiny`, `base`, `small`, `medium`, `large-v3`, etc. |
| `--output, -o` | Ruta exacta del archivo `.txt` de salida |
| `--output-dir, -d` | Carpeta donde guardar el `.txt` (nombre auto-generado) |
| `--verbose, -v` | Muestra el texto transcrito en la terminal en tiempo real |
| `--gpu` | Acelera con GPU (CUDA) |
| `--help, -h` | Muestra la ayuda |

### Ejemplos

```bash
# Transcripción rápida con modelo pequeño
transcribe transcribe clase.wav --model tiny

# Guardar en una carpeta específica
transcribe transcribe entrevista.mp3 -d "C:\Users\Zamyr\Documentos"

# Precisión máxima con GPU
transcribe transcribe podcast.mp3 --model large-v3 --gpu
```

### Comandos

- `transcribe transcribe <archivo>` — transcribe un archivo de audio
- `transcribe list-models` — lista los modelos disponibles

### Notas

- El modelo se descarga automáticamente la primera vez que transcribes.
- Idioma predeterminado: **español**.
- Por defecto usa CPU con cuantización `int8`. Activa `--gpu` si tienes una GPU NVIDIA compatible.

---

## License

MIT
