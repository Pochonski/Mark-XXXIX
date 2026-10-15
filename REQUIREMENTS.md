# JarvisPocho - Requirements

## System

- **OS**: Linux (Arch Linux with Hyprland tested)
- **Python**: 3.12 recomendado (3.11 o 3.14 también sirven)
- **Desktop**: Hyprland / Wayland
- **Display**: :0 (`run.sh` lo fija + `QT_QPA_PLATFORM=xcb`)

## Python Packages

Core dependencies (install via `pip install -r requirements.txt`):

| Package | Purpose |
|--------|---------|
| sounddevice | Audio input/output |
| google-genai | Gemini API client |
| google-generativeai | Legacy Gemini API |
| PyQt6 | GUI interface |
| pyautogui | Keyboard/mouse control |
| pyperclip | Clipboard access |
| psutil | System metrics |
| opencv-python | Screen processing |
| numpy | Audio processing |
| mss | Screenshot capture |
| playwright | Browser automation |
| requests | HTTP requests |
| beautifulsoup4 | Web scraping |
| duckduckgo-search | Web search |
| python-pptx | PowerPoint files |
| youtube-transcript-api | YouTube transcripts |
| send2trash | Safe file deletion |

## System Packages (optional)

For full functionality:

```bash
# Wayland input (obligatorio para typing en Hyprland) + clipboard + audio
sudo pacman -S --needed wtype wl-clipboard gst-libav gst-plugins-base

# Screen capture
sudo pacman -S scrot gnome-screenshot     # Screenshot tools

# Window management
sudo pacman -S wmctrl xdotool             # Window control

# Display
sudo pacman -S xclip xdotool               # Clipboard/X11 utils
```

## Environment Variables

Set automatically by `run.sh` and `start-clap-listener.sh`:

```bash
export DISPLAY="${DISPLAY:-:0}"
export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
export QT_QPA_PLATFORM=xcb
export XDG_DESKTOP_DIR=$HOME/Desktop
export XDG_DOWNLOAD_DIR=$HOME/Downloads
export XDG_DOCUMENTS_DIR=$HOME/Documents
export XDG_PICTURES_DIR=$HOME/Pictures
export XDG_MUSIC_DIR=$HOME/Music
export XDG_VIDEOS_DIR=$HOME/Videos
```

## Files

### Required
- `config/api_keys.json` - Must contain: `{"gemini_api_key": "YOUR_KEY", "os_system": "linux"}`
- `face.png` - JARVIS avatar image (256x256 PNG)

### Created automatically
- `.venv/` - Python virtual environment
- `memory/long_term.json` - User memory (created on first run)

## Hardware

- **Microphone** - Required for voice input and clap detection
- **Speaker** - Required for JARVIS audio output

## Optional Services

### Systemd (auto-start clap listener on boot)

```bash
systemctl --user enable mark-xxxix-clap
systemctl --user start mark-xxxix-clap
```

## Quick Install

```bash
cd ~/Projects/JarvisPocho
python3 setup.py   # crea .venv (uv), instala deps + chromium, verifica api_keys
# --- o manual: ---
~/.local/bin/uv venv .venv --python 3.12
~/.local/bin/uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -m playwright install chromium
```

## Port Conflicts

If port issues occur, verify no other process using:
```bash
ps aux | grep -E "python|sounddevice" | grep -v grep
```