"""Buat graf sintetis: cluster sempurna lalu diberi noise."""
import os
import random


def buat(path, ukuran, noise, seed):
    rng = random.Random(seed)
    lab = [c for c, s in enumerate(ukuran) for _ in range(s)]
    rng.shuffle(lab)
    n = len(lab)
    edges = [(u + 1, v + 1) for u in range(n) for v in range(u + 1, n)
             if (lab[u] == lab[v]) != (rng.random() < noise)]
    with open(path, "w", newline="\n") as f:
        f.write(f"p cep {n} {len(edges)}\n")
        f.writelines(f"{u} {v}\n" for u, v in edges)


if __name__ == "__main__":
    os.makedirs("dataset", exist_ok=True)
    buat("dataset/exact001.gr", [4, 3, 3], 0.05, 1)
    buat("dataset/exact002.gr", [6, 5, 5, 4], 0.05, 2)
    buat("dataset/exact003.gr", [8, 7, 5], 0.08, 3)
    buat("dataset/heur001.gr", [10] * 10, 0.02, 4)
    buat("dataset/heur002.gr", [20] * 15, 0.01, 5)
    print("Dataset dibuat di folder dataset/")
