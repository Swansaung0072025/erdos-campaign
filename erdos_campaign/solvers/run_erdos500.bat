@echo off
REM Persistent runner for Erdős Problem #500 (3-uniform Turán)
REM Runs incremental n values with MaxSAT

cd /d C:\Users\NYAN SWAN SAUNG\ERDOS_AUTONOMOUS_RESEARCH
set PYTHON=.venv\Scripts\python.exe
set SCRIPT=erdos_campaign\encoders\erdos500_maxsat.py
set LOG=erdos_campaign\results\erdos500_run.log

echo [%DATE% %TIME%] Starting Erdos #500 persistent run >> %LOG%

for %%n in (9 10 11 12 13 14 15 16 17 18 19 20) do (
    echo [%DATE% %TIME%] Testing n=%%n >> %LOG%
    %PYTHON% %SCRIPT% --n %%n >> %LOG% 2>&1
    if errorlevel 1 (
        echo [%DATE% %TIME%] n=%%n FAILED or TIMEOUT >> %LOG%
    ) else (
        echo [%DATE% %TIME%] n=%%n COMPLETED >> %LOG%
    )
)

echo [%DATE% %TIME%] Erdos #500 run finished >> %LOG%