@echo off
echo.
echo  ================================================
echo   Casey - BCG Case Interview Practice
echo  ================================================
echo.

if "%ANTHROPIC_API_KEY%"=="" (
    echo  ERROR: ANTHROPIC_API_KEY is not set.
    echo.
    echo  Set it with:
    echo    set ANTHROPIC_API_KEY=sk-ant-...
    echo.
    echo  Or add it permanently via System Environment Variables.
    echo.
    pause
    exit /b 1
)

echo  Starting Casey on http://localhost:5000
echo  Press Ctrl+C to stop.
echo.
python app.py
pause
