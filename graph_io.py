"""Baca/tulis format PACE 2021 (Cluster Editing)."""
import sys


def baca_graf(path=None):
    """Return (n, adj). path None = baca dari stdin. Vertex internal 0..n-1."""
    f = open(path, encoding="utf-8-sig") if path else sys.stdin
    n, adj = 0, []
    with f:
        for baris in f:
            p = baris.split()
            if not p or p[0] == "c":
                continue
            if p[0] == "p":
                n = int(p[2])
                adj = [set() for _ in range(n)]
                continue
            u, v = int(p[0]) - 1, int(p[1]) - 1
            if not (0 <= u < n and 0 <= v < n):
                raise ValueError(f"Edge di luar rentang: {baris.strip()}")
            if u != v:
                adj[u].add(v)
                adj[v].add(u)
            print(p, u,v)
            # print(u,v,adj[u],'=,',adj[v],"\n")
    # print(n, adj)
    return n, adj


def daftar_edit(adj, label):
    """Edge yang harus ditambah/dihapus agar sesuai label cluster."""
    anggota = {}
    for v, c in enumerate(label):
        anggota.setdefault(c, []).append(v)
    edit = [(u, v) for u in range(len(adj)) for v in adj[u]
            if u < v and label[u] != label[v]]                 # hapus
    for isi in anggota.values():
        edit += [(u, v) for i, u in enumerate(isi) for v in isi[i + 1:]
                 if v not in adj[u]]                           # tambah
    return edit


def tulis_edit(edit, path=None):
    teks = "".join(f"{u + 1} {v + 1}\n" for u, v in edit)
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(teks)
    else:
        sys.stdout.write(teks)
