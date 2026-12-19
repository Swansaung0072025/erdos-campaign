@echo off
REM Master campaign launcher - deploys persistent runners via Task Scheduler

cd /d C:\Users\NYAN SWAN SAUNG\ERDOS_AUTONOMOUS_RESEARCH
set PYTHON=.venv\Scripts\python.exe

echo Starting Erdős Campaign - %DATE% %TIME%

REM 1. Deploy Task Scheduler for #500 (3-uniform Turán) - MaxSAT persistent
schtasks /create /tn "Erdos500_Turan" /tr "\"%PYTHON%\" erdos_campaign\encoders\erdos500_maxsat.py --n 9" /sc once /st 00:00 /f

REM 2. Deploy Task Scheduler for #64 (Cycle 2^k) - SAT persistent
schtasks /create /tn "Erdos64_Cycle2k" /tr "\"%PYTHON%\" erdos_campaign\encoders\erdos64_correct.py --n 13 --drat" /sc once /st 00:00 /f

REM 3. Run immediate verification
%PYTHON% -c "
import sys
sys.path.insert(0, '05_COMPUTATIONS')
from convex_layer_profiles import *
from independent_checkers.drat_checker import DRATChecker
print('Campaign verification OK')
" >> erdos_campaign\results\campaign_verify.log 2>&1

echo Campaign scheduled. Check Task Scheduler and logs in erdos_campaign\results\
echo To run immediate: start "Erdos500" /b %PYTHON% erdos_campaign\encoders\erdos500_maxsat.py --n 9
echo                 start "Erdos64" /b %PYTHON% erdos_campaign\encoders\erdos64_correct.py --n 13 --drat