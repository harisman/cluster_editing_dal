@echo off
cd /d "%~dp0"
python test_solver.py
python exact.py dataset\exact\exact012.gr -o hasil_exact.txt
:: python heuristic.py dataset\heuristic\heur001.gr --time-limit 30 -o hasil_heuristic.txt
echo Selesai. Lihat hasil_exact.txt dan hasil_heuristic.txt
pause
