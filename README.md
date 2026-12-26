# Cluster Editing (Python, Windows)

Implementasi ulang yang disederhanakan dari ide KaPoCE, **bukan** port kode C++ aslinya.
Ditujukan untuk penyelesaian tugas DAL

## Kebutuhan
Python 3.8+ (centang "Add Python to PATH" saat instalasi). Tidak perlu library tambahan.

## Cara pakai
Klik dua kali `run.bat`, atau lewat Command Prompt / PowerShell:

    python exact.py dataset\exact\exact001.gr -o edits.txt
    python heuristic.py dataset\heuristic\heur001.gr --time-limit 100 -o edits.txt
    python test_solver.py
    python generate_dataset.py

## Format
Input: `p cep <jumlah_vertex> <jumlah_edge>`, lalu satu edge `u v` per baris (mulai dari 1).
Output: satu edit `u v` per baris. Jika edge ada di input berarti dihapus, jika tidak ada berarti ditambah.

## Batasan
- `exact.py` hanya praktis untuk graf kecil atau komponen kecil (kira-kira puluhan vertex).
- `heuristic.py` tidak menjamin optimal.
- Dataset di sini bisa bersifat sintetis. Hanya beberapa Instance resmi yang di ambil dari [https://pacechallenge.org/2021/](https://pacechallenge.org/2021/tracks/) untuk ujicoba hasil edit
