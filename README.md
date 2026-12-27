# pyCatia Sandbox - 3D Modeling

Project for automated 3D modeling in CATIA V5 using the `pycatia` Python library.

## Prerequisites

- Windows
- Python 3.14 (downloaded from [python.org](https://www.python.org/downloads/); during installation check **Add Python to PATH**)
- CATIA V5 running before executing the script

## Fresh install

### 1. Create the folder

Open PowerShell or CMD and run:

    cd C:\Users
    mkdir "pyCatia sandbox"
    cd "pyCatia sandbox"

### 2. Create the virtual environment

In PowerShell, inside the `pyCatia sandbox` folder, run:

    python -m venv env

If the `python` command is not recognized, use the full path to the installed Python 3.14 instead:

    & "$env:LOCALAPPDATA\Programs\Python\Python314\python.exe" -m venv env

After execution, an `env` folder containing the virtual environment will appear in the folder.

### 3. Activate the environment

    .\env\Scripts\Activate.ps1

If PowerShell blocks script execution, run once:

    Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

then activate the environment again. The command prompt should now start with `(env)`.

### 4. Install pycatia

    pip install pycatia

### 5. Add project files

Into the folder `C:\Users\pyCatia sandbox` add:

- `startup.py` - runs, opens or creates the Part document, calls `model.py`, saves the document
- `model.py` - contains the `modelTheModel()` function where the model geometry is defined
- `python_launch.bat` (or `.cmd`) - batch file that activates `env` and runs `startup.py`

### 6. Contents of `python_launch.bat`

    @echo off
    cd /d "C:\Users\pyCatia sandbox"
    call env\Scripts\activate.bat
    python startup.py
    pause

## Usage

1. Start CATIA V5.
2. Double-click `python_launch.bat`.
3. The script will:
   - favor an already open `Part_X.CATPart` document if one exists in CATIA
   - otherwise create a new `Part_X.CATPart` with the first free number on disk
   - switch to the Part Design workbench
   - call `modelTheModel()` from `model.py`
   - save the document (`save` if it was already open, `save_as` if new)

## Editing the model

All model geometry is defined in `model.py` inside the `modelTheModel()` function. To change the model, edit that function and run `python_launch.bat` again.

## Notes

- CATIA V5 must be running before launching the batch file.
- If `catia()` fails to connect, register the CATIA COM server: in an administrator CMD, enter the folder containing `cnext.exe` and run `cnext.exe /regserver`.
- Documents are saved to `C:\Users\pyCatia sandbox`.
