# SFX Previewer

A lightweight sound effects (SFX) organizer and viewer, focused on performance and a modern, dark-themed interface.

## 🚀 How to Compile (Generate the .exe)

To transform the script into a standalone executable (.exe), we use PyInstaller. Follow these steps:

### 1. Prerequisites
Ensure you have Python installed and your virtual environment (.venv) activated.

### 2. Install dependencies
Inside the project folder, install the necessary libraries:
```bash
pip install -r requirements.txt
```

### 3. Generate the executable
Use the command below to compile the code into a single file.
``` bash
    python -m PyInstaller --noconsole --onefile --name "SFXPreviewer" --collect-all pygame main.py
```

