@echo off
REM Persistent runner for Erdős Problem #64 (Cycle of length 2^k in min-deg-3 graphs)

cd /d C:\Users\NYAN SWAN SAUNG\ERDOS_AUTONOMOUS_RESEARCH
set PYTHON=.venv\Scripts\python.exe
set SCRIPT=erdos_campaign\encoders\erdos64_correct.py
set LOG=erdos_campaign\results\erdos64_run.log

echo [%DATE% %TIME%] Starting Erdos #64 persistent run >> %LOG%

for %%n in (13 14 15 16 17 18 19 20) do (
    echo [%DATE% %TIME%] Testing n=%%n >> %LOG%
    timeout /t 3600 /nobreak >nul
    %PYTHON% %SCRIPT% --n %%n --drat >> %LOG% 2>&1
    if errorlevel 1 (
        echo [%DATE% %TIME%] n=%%n FAILED or TIMEOUT >> %LOG%
    ) else (
        echo [%DATE% %TIME%] n=%%n COMPLETED >> %LOG%
    )
)

echo [%DATE% %TIME%] Erdos #64 run finished >> %LOG%