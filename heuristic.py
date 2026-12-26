"""Solver heuristik: local search (pindah vertex + gabung cluster) dengan restart/perturbasi."""
import argparse
import random
import time
from collections import Counter

from graph_io import baca_graf, daftar_edit, tulis_edit


def local_search(adj, label, rng, batas):
    ukuran = Counter(label)
    baru = max(label, default=0) + 1
    urut = list(range(len(adj)))
    berubah = True
    while berubah and time.time() < batas:
        berubah = False
        rng.shuffle(urut)
        for v in urut:                      # pindahkan satu vertex
            lama = label[v]
            ukuran[lama] -= 1
            tetangga = Counter(label[u] for u in adj[v])
            # gain = ukuran - 2*tetangga (makin kecil makin baik; sendirian = 0)
            terbaik, nilai = lama, ukuran[lama] - 2 * tetangga[lama]
            for c, k in tetangga.items():
                if ukuran[c] - 2 * k < nilai:
                    terbaik, nilai = c, ukuran[c] - 2 * k
            if nilai > 0:
                terbaik, baru = baru, baru + 1
            label[v] = terbaik
            ukuran[terbaik] += 1
            berubah |= terbaik != lama
        antar = Counter()                   # gabungkan dua cluster
        for u in range(len(adj)):
            for v in adj[u]:
                if label[u] < label[v]:
                    antar[label[u], label[v]] += 1
        dipakai, peta = set(), {}
        for (a, b), k in antar.most_common():
            if a not in dipakai and b not in dipakai and 2 * k > ukuran[a] * ukuran[b]:
                peta[b] = a
                dipakai |= {a, b}
                ukuran[a] += ukuran.pop(b)
        if peta:
            label[:] = [peta.get(c, c) for c in label]
            berubah = True
    return label


def biaya(adj, label):
    ukuran = Counter(label)
    m = sum(map(len, adj)) // 2
    dalam = sum(label[u] == label[v] for u in range(len(adj)) for v in adj[u]) // 2
    return sum(s * (s - 1) // 2 for s in ukuran.values()) + m - 2 * dalam


def selesaikan(adj, batas_waktu=10.0, seed=0, maks_stagnan=300, log=False):
    n = len(adj)
    rng = random.Random(seed)
    batas = time.time() + batas_waktu
    terbaik = local_search(adj, list(range(n)), rng, batas)
    nilai, stagnan = biaya(adj, terbaik), 0
    while time.time() < batas and stagnan < maks_stagnan and nilai > 0:
        label = terbaik[:]
        for _ in range(rng.randint(1, max(2, n // 20))):   # perturbasi
            v = rng.randrange(n)
            if adj[v] and rng.random() < 0.7:
                u = rng.choice(sorted(adj[v]))
                for w in adj[u] | {u}:
                    if rng.random() < 0.7:
                        label[w] = label[u]
            else:
                label[v] = max(label) + 1
        local_search(adj, label, rng, batas)
        baru = biaya(adj, label)
        stagnan = 0 if baru < nilai else stagnan + 1
        if baru <= nilai:
            if log and baru < nilai:
                print(f"c biaya terbaik: {baru}", flush=True)
            terbaik, nilai = label, baru
    return terbaik


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("input", nargs="?")
    ap.add_argument("-o", "--output")
    ap.add_argument("--time-limit", type=float, default=60)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--enable-logging", action="store_true")
    a = ap.parse_args()
    _, adj = baca_graf(a.input)
    label = selesaikan(adj, a.time_limit, a.seed, log=a.enable_logging)
    tulis_edit(daftar_edit(adj, label), a.output)
