@echo off
cd /d "%~dp0"
if exist "private\world.cmd" call "private\world.cmd"
if not defined WORLD_PYTHON set "WORLD_PYTHON=python"
"%WORLD_PYTHON%" -B tools\world\server.py
if errorlevel 1 pause
