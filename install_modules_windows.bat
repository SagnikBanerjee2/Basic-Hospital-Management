@echo off
setlocal ENABLEDELAYEDEXPANSION

echo.
echo ===============================================
echo  Python module installer for your project
echo  Modules: reportlab, mysql-connector-python
echo  Notes: subprocess, tkinter, datetime, and re 
echo        are part of Python (no pip install needed)
echo ===============================================
echo.

:: Detect Python
where py >nul 2>nul
if %errorlevel%==0 (
  set "PYEXEC=py"
  set "PIPCMD=py -m pip"
) else (
  where python >nul 2>nul
  if %errorlevel%==0 (
    set "PYEXEC=python"
    set "PIPCMD=python -m pip"
  ) else (
    echo ERROR: Python not found in PATH.
    echo Download from https://www.python.org/downloads/ and re-run this installer.
    pause
    exit /b 1
  )
)

echo Upgrading pip...
%PIPCMD% install --upgrade pip

echo.
echo Installing required pip packages...
%PIPCMD% install reportlab mysql-connector-python

echo.
echo Verifying built-in modules (no install required)...
%PYEXEC% -c "import subprocess, tkinter, datetime, re; print('subprocess, tkinter, datetime, and re are available.')"
if %errorlevel% neq 0 (
  echo.
  echo WARNING: Could not import one or more built-in modules.
  echo On Windows, tkinter is included with the standard Python installer.
  echo If you see an error, reinstall Python from python.org and ensure "tcl/tk and IDLE" is selected.
)

echo.
echo All done.
pause

