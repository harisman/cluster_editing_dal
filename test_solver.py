import itertools
import random
import unittest

from exact import selesaikan_exact
from graph_io import daftar_edit
from heuristic import selesaikan


def brute(adj):
    n = len(adj)
    return min(len(daftar_edit(adj, l)) for l in itertools.product(range(n), repeat=n))


class Uji(unittest.TestCase):
    def test_vs_brute_force(self):
        rng = random.Random(7)
        for _ in range(40):
            n = rng.randint(1, 6)
            adj = [set() for _ in range(n)]
            for u, v in itertools.combinations(range(n), 2):
                if rng.random() < 0.5:
                    adj[u].add(v)
                    adj[v].add(u)
            opt = brute(adj)
            self.assertEqual(len(daftar_edit(adj, selesaikan_exact(adj))), opt)
            self.assertGreaterEqual(len(daftar_edit(adj, selesaikan(adj, 1))), opt)


if __name__ == "__main__":
    unittest.main()
