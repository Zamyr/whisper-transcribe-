import argparse
import sys
import os
import time
import shutil

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

from faster_whisper import WhisperModel

MODELS_INFO = {
    "tiny": "~75 MB",
    "base": "~140 MB",
    "small": "~460 MB",
    "medium": "~1.5 GB",
    "large": "~3 GB",
    "large-v2": "~3 GB",
    "large-v3": "~3 GB",
}

HELP_TEXT = """
Uso: transcribe <comando> [opciones]

Comandos:
  transcribe <archivo>   Transcribe audio a texto
  list-models            Muestra modelos disponibles

Opciones de transcribe:
  --model, -m <nombre>   Modelo a usar (default: base)
  --output, -o <archivo> Ruta exacta del .txt de salida
  --output-dir, -d <dir> Directorio para el .txt (nombre auto-generado)
  --verbose, -v          Muestra el texto en tiempo real
  --gpu                  Usar GPU (CUDA) en vez de CPU
  --help, -h             Muestra esta ayuda

Idioma: espanol (por defecto)
GPU: desactivada por defecto, activar con --gpu
Modelo: faster-whisper (https://github.com/guillaumekln/faster-whisper)
"""

def _progress_bar(fraction, width):
    filled = int(width * fraction)
    return "█" * filled + "░" * (width - filled)

def _fmt_time(seconds):
    m, s = divmod(int(seconds), 60)
    return f"{m}:{s:02d}"

def list_models():
    print("Modelos disponibles:")
    print(f"  {'Modelo':<12} {'Tamano':<12}")
    print(f"  {'-'*24}")
    for name, size in MODELS_INFO.items():
        print(f"  {name:<12} {size:<12}")

def transcribe(args):
    audio_path = args.audio
    if not os.path.exists(audio_path):
        print(f"Error: archivo no encontrado: {audio_path}")
        sys.exit(1)

    supported = (".mp3", ".wav", ".m4a", ".ogg", ".flac", ".wma", ".aac", ".mp4", ".mkv", ".webm")
    if not audio_path.lower().endswith(supported):
        print(f"Error: formato no soportado. Usa: {', '.join(supported)}")
        sys.exit(1)

    model_name = args.model or "base"

    if args.gpu:
        device = "cuda"
        compute = "float16"
        print(f"Cargando modelo '{model_name}' en GPU...")
    else:
        device = "cpu"
        compute = "int8"
        print(f"Cargando modelo '{model_name}' en CPU...")

    print(f"Tamano: {MODELS_INFO.get(model_name, 'desconocido')}")
    print("Primera carga puede tomar tiempo (descarga el modelo).\n")

    model = WhisperModel(model_name, device=device, compute_type=compute)

    print(f"Transcribiendo: {audio_path}")

    segments, info = model.transcribe(audio_path, language="es", beam_size=5)

    result_lines = []
    duration = info.duration
    start_time = time.time()
    cols = shutil.get_terminal_size((80, 20)).columns

    for segment in segments:
        text = segment.text.strip()
        if not text:
            continue

        if args.verbose:
            line = f"[{segment.start:.2f}s -> {segment.end:.2f}s] {text}"
            print(line)
            result_lines.append(line)
        else:
            result_lines.append(text)
            progress = min(segment.end / duration, 1.0) if duration > 0 else 0
            elapsed = time.time() - start_time
            bar_width = min(cols - 30, 40)
            bar = _progress_bar(progress, max(bar_width, 10))
            print(f"\rProgreso: [{bar}] {progress*100:.0f}%  ({_fmt_time(elapsed)})", end="", flush=True)

    if not args.verbose:
        print()

    full_text = "\n".join(result_lines)

    base_name = os.path.splitext(os.path.basename(audio_path))[0]

    if args.output_dir:
        output_dir = args.output_dir
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, f"{base_name}.txt")
    elif args.output:
        output_path = args.output
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
    else:
        output_path = f"{base_name}.txt"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"Guardado en: {output_path}")

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("--help", "-h"):
        print(HELP_TEXT)
        return

    command = sys.argv[1]

    if command == "list-models":
        list_models()
        return

    if command == "transcribe":
        parser = argparse.ArgumentParser(add_help=False)
        parser.add_argument("audio", nargs="?", help="Ruta al archivo de audio")
        parser.add_argument("--model", "-m", default="base", help="Modelo a usar (default: base)")
        parser.add_argument("--output", "-o", help="Ruta exacta del .txt de salida")
        parser.add_argument("--output-dir", "-d", help="Directorio para guardar el .txt (nombre auto-generado)")
        parser.add_argument("--verbose", "-v", action="store_true", help="Mostrar timestamps")
        parser.add_argument("--gpu", action="store_true", help="Usar GPU en vez de CPU")
        parser.add_argument("--help", "-h", action="store_true", help="Mostrar ayuda")

        args, unknown = parser.parse_known_args(sys.argv[2:])

        if args.help or not args.audio:
            print(HELP_TEXT)
            return

        transcribe(args)
    else:
        print(f"Comando desconocido: {command}")
        print(HELP_TEXT)
        sys.exit(1)

if __name__ == "__main__":
    main()
