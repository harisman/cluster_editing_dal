"""Solver exact: branch and bound per komponen terhubung."""
import argparse
import sys
import time

from graph_io import baca_graf, daftar_edit, tulis_edit
from heuristic import biaya, selesaikan


def komponen(adj):
    dilihat = set()
    for s in range(len(adj)):
        if s in dilihat:
            continue
        urut, i = [s], 0
        dilihat.add(s)
        while i < len(urut):          # urutan BFS membantu pruning
            for u in sorted(adj[urut[i]] - dilihat):
                dilihat.add(u)
                urut.append(u)
            i += 1
        yield urut


def batas_p3(adj, i):
    """Lower bound: segitiga konflik (u-v-w, u-w tidak ada) yang tidak berbagi pasangan."""
    dipakai, hasil = set(), 0
    for v in range(i, len(adj)):
        nb = sorted(u for u in adj[v] if u >= i)
        for a, u in enumerate(nb):
            for w in nb[a + 1:]:
                if w in adj[u]:
                    continue
                pasangan = [frozenset(p) for p in ((u, v), (v, w), (u, w))]
                if not dipakai.intersection(pasangan):
                    dipakai.update(pasangan)
                    hasil += 1
    return hasil


def bnb(adj, batas):
    n = len(adj)
    awal = selesaikan(adj, batas_waktu=2.0)
    terbaik = [biaya(adj, awal), awal]
    suffix = [batas_p3(adj, i) for i in range(n + 1)]
    cluster, label = [], [0] * n

    def ongkos(v, c, i):
        k = len(adj[v] & c)
        lain = sum(1 for u in adj[v] if u < i) - k
        return len(c) - k + lain

    def cari(i, total):
        if time.time() > batas:
            raise TimeoutError
        if i == n:
            if total < terbaik[0]:
                terbaik[:] = [total, label[:]]
            return
        sisa = suffix[i]              # pasangan (sudah ditempatkan, belum) + P3
        for v in range(i, n):
            derajat = sum(1 for u in adj[v] if u < i)
            sisa += min([derajat] + [ongkos(v, c, i) for c in cluster])
            if total + sisa >= terbaik[0]:
                return
        pilihan = sorted((ongkos(i, c, i), j) for j, c in enumerate(cluster))
        pilihan.append((sum(1 for u in adj[i] if u < i), len(cluster)))
        for tambah, j in sorted(pilihan):
            if j == len(cluster):
                cluster.append(set())
            cluster[j].add(i)
            label[i] = j
            cari(i + 1, total + tambah)
            cluster[j].discard(i)
            if not cluster[j]:
                cluster.pop()

    cari(0, 0)
    return terbaik[1]


def selesaikan_exact(adj, batas_waktu=float("inf")):
    sys.setrecursionlimit(max(1000, len(adj) + 100))
    batas = time.time() + batas_waktu
    label, offset = [0] * len(adj), 0
    for urut in komponen(adj):
        idx = {v: i for i, v in enumerate(urut)}
        sub = [{idx[u] for u in adj[v]} for v in urut]
        hasil = bnb(sub, batas)
        for v, c in zip(urut, hasil):
            label[v] = offset + c
        offset += max(hasil) + 1
    return label


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("input", nargs="?")
    ap.add_argument("-o", "--output")
    ap.add_argument("--time-limit", type=float, default=float("inf"))
    a = ap.parse_args()
    _, adj = baca_graf(a.input)
    try:
        label = selesaikan_exact(adj, a.time_limit)
    except TimeoutError:
        sys.exit("Waktu habis, solusi optimal belum terbukti. Gunakan heuristic.py.")
    tulis_edit(daftar_edit(adj, label), a.output)
