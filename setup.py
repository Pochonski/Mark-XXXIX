"""JarvisPocho — setup wizard (Arch Linux + Hyprland).

Uso:
    python3 setup.py

Hace:
  1. Crea .venv con `uv` (recomendado, no requiere pip del sistema)
     o con `python -m venv` como fallback.
  2. Instala requirements.txt (ya saneado para Linux).
  3. Instala navegadores Playwright (chromium).
  4. Verifica config/api_keys.json (lo crea vacío si falta).

NOTA: los paquetes del sistema (wtype, wl-clipboard, etc.) NO se instalan
desde aquí porque requieren sudo. Instálalos manual:
    sudo pacman -S --needed wtype wl-clipboard gst-libav gst-plugins-base \\
        wmctrl xdotool scrot gnome-screenshot xclip
"""

import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
VENV = BASE / ".venv"
VENV_PY = VENV / "bin" / "python"


def run(cmd, **kw):
    print(f"$ {' '.join(str(c) for c in cmd)}")
    subprocess.run(cmd, check=True, cwd=str(BASE), **kw)


def main() -> None:
    if not VENV.exists():
        uv = shutil.which("uv") or str(Path.home() / ".local" / "bin" / "uv")
        if shutil.which("uv") or Path(uv).exists():
            print("Creating .venv with uv (Python 3.12)...")
            run([uv, "venv", str(VENV), "--python", "3.12"])
        else:
            print("Creating .venv with python -m venv...")
            run([sys.executable, "-m", "venv", str(VENV)])

    py = str(VENV_PY) if VENV_PY.exists() else sys.executable

    print("Installing requirements...")
    uv = shutil.which("uv")
    if uv:
        run([uv, "pip", "install", "--python", py, "-r", "requirements.txt"])
    else:
        run([py, "-m", "pip", "install", "-r", "requirements.txt"])

    print("Installing Playwright browsers (chromium)...")
    run([py, "-m", "playwright", "install", "chromium"])

    cfg = BASE / "config" / "api_keys.json"
    if not cfg.exists():
        print("Creating empty config/api_keys.json — pon tu key de Gemini:")
        cfg.write_text(
            '{\n  "gemini_api_key": "YOUR_API_KEY_HERE",\n  "os_system": "linux"\n}\n',
            encoding="utf-8",
        )
    else:
        print("config/api_keys.json already exists — ok.")

    print("\nSetup complete! Run './run.sh' to start JarvisPocho.")


if __name__ == "__main__":
    main()
