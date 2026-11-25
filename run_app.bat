@echo off
title Book Seva - Streamlit PWA
echo ========================================================
echo   Hare Krishna! Starting Book Seva PWA Application...
echo   Taking Srila Prabhupada's Mission to Every Home
echo ========================================================
echo.
echo Installing requirements (if not already installed)...
python -m pip install -r requirements.txt
echo.
echo Starting Streamlit on http://localhost:8501 ...
streamlit run app.py
pause
