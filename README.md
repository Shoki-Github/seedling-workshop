# Seedling Workshop

A starter project for learning Python automation scripts and web apps.

## What's inside

| Path | What it is |
|------|------------|
| `automation/hello_task.py` | A small script that adds a timestamped line to `automation/log.txt` |
| `webapp/app.py` | A minimal Flask web app |
| `requirements.txt` | The list of packages this project uses |
| `.venv/` | The virtual environment (a private copy of Python and packages for this project) |

## 1. Open a terminal in this folder

In PowerShell:

```powershell
cd $HOME\Documents\seedling-workshop
```

## 2. Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

You'll see `(.venv)` at the start of your prompt. That means `python` and `pip`
now use this project's packages. Type `deactivate` to turn it off.

> If PowerShell says running scripts is disabled, run this once, then try again:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## 3. Run the automation script

```powershell
python automation\hello_task.py
```

Each run adds a line like `Task ran at 2026-11-25 14:03:12` to `automation\log.txt`.

## 4. Run the web app

```powershell
python webapp\app.py
```

Open <http://127.0.0.1:5000/> in your browser. Press `Ctrl+C` in the terminal to stop the server.

## Installing packages

```powershell
pip install -r requirements.txt   # install everything this project needs
pip install some-package           # add a new package
pip freeze > requirements.txt      # save the updated package list
```

Installed packages: `flask` (web apps), `requests` (calling websites/APIs),
`openpyxl` (Excel files), `schedule` (running tasks on a timer).
