@echo off
echo.
echo  Booting SynergyDesk(TM) Triage Interface...
echo  (This may take a moment — the server is in Birmingham)
echo.

REM Check for ANTHROPIC_API_KEY
if "%ANTHROPIC_API_KEY%"=="" (
    echo  ERROR: ANTHROPIC_API_KEY environment variable not set.
    echo.
    echo  Please set it before running:
    echo    set ANTHROPIC_API_KEY=your-key-here
    echo.
    pause
    exit /b 1
)

python game.py
pause
