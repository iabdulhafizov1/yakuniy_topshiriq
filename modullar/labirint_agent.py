"""
Modul 7: Labirint Agenti (20-dars)
BFS (eng qisqa yo'l) va Q-learning agenti taqqoslanishi.
"""
import os
import random
from collections import deque


class LabirintAgenti:
    HARAKATLAR = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # yuqori, past, chap, o'ng

    def __init__(self, data_dir="data"):
        yol = os.path.join(data_dir, "labirint.txt")
        self.grid = [q.strip() for q in open(yol, encoding="utf-8").read().split() if q.strip()]
        self.h = len(self.grid)
        self.w = len(self.grid[0])
        self.bosh = self._top("S")
        self.maqsad = self._top("M")
        self.bfs_yol = self.bfs()
        self.Q = {}
        self._q_orgat()
        self.q_yol = self.q_yoli()

    def _top(self, belgi):
        for r in range(self.h):
            for c in range(self.w):
                if self.grid[r][c] == belgi:
                    return (r, c)
        raise ValueError(f"{belgi} topilmadi")

    def _mumkinmi(self, r, c):
        return 0 <= r < self.h and 0 <= c < self.w and self.grid[r][c] != "#"

    def bfs(self, bosh=None):
        if bosh is None:
            bosh = self.bosh
        navbat = deque([(bosh, [bosh])])
        korilgan = {bosh}
        while navbat:
            (r, c), yol = navbat.popleft()
            if (r, c) == self.maqsad:
                return yol
            for dr, dc in self.HARAKATLAR:
                nr, nc = r + dr, c + dc
                if self._mumkinmi(nr, nc) and (nr, nc) not in korilgan:
                    korilgan.add((nr, nc))
                    navbat.append(((nr, nc), yol + [(nr, nc)]))
        return []

    def _q_orgat(self, epizodlar=600, alpha=0.2, gamma=0.95, eps=0.2):
        rng = random.Random(42)
        for r in range(self.h):
            for c in range(self.w):
                if self.grid[r][c] != "#":
                    self.Q[(r, c)] = [0.0] * 4

        for _ in range(epizodlar):
            holat = self.bosh
            for _ in range(200):
                if holat == self.maqsad:
                    break
                if rng.random() < eps:
                    a = rng.randrange(4)
                else:
                    q_vals = self.Q[holat]
                    max_q = max(q_vals)
                    eng_yaxshilar = [i for i, v in enumerate(q_vals) if v == max_q]
                    a = rng.choice(eng_yaxshilar)

                dr, dc = self.HARAKATLAR[a]
                nr, nc = holat[0] + dr, holat[1] + dc
                if not self._mumkinmi(nr, nc):
                    yangi = holat
                    mukofot = -5.0
                elif (nr, nc) == self.maqsad:
                    yangi = (nr, nc)
                    mukofot = 50.0
                else:
                    yangi = (nr, nc)
                    mukofot = -1.0

                self.Q[holat][a] += alpha * (mukofot + gamma * max(self.Q[yangi]) - self.Q[holat][a])
                holat = yangi

    def q_yoli(self, max_qadam=100):
        holat = self.bosh
        yol = [holat]
        for _ in range(max_qadam):
            if holat == self.maqsad:
                break
            a = max(range(4), key=lambda i: self.Q[holat][i])
            dr, dc = self.HARAKATLAR[a]
            nr, nc = holat[0] + dr, holat[1] + dc
            if not self._mumkinmi(nr, nc) or (nr, nc) in yol:
                break
            holat = (nr, nc)
            yol.append(holat)
        return yol

    def xulosa(self) -> dict:
        bfs_qadam = len(self.bfs_yol) - 1
        q_qadam = len(self.q_yol) - 1 if self.q_yol[-1] == self.maqsad else -1
        return {
            "bfs_qadamlar": bfs_qadam,
            "q_learning_qadamlar": q_qadam,
            "farq": (q_qadam - bfs_qadam) if q_qadam != -1 else None,
            "yol": self.q_yol if q_qadam != -1 else self.bfs_yol,
        }
