import sys
import timeit
import matplotlib.pyplot as plt
from functools import lru_cache

sys.setrecursionlimit(2000)


@lru_cache(maxsize=None)
def fibonacci_lru(n):
    if n <= 1:
        return n
    return fibonacci_lru(n - 1) + fibonacci_lru(n - 2)


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = None


class SplayTree:
    def __init__(self):
        self.root = None

    def _left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left is not None:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _right_rotate(self, x):
        y = x.left
        x.left = y.right
        if y.right is not None:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def splay(self, n):
        while n.parent is not None:
            if n.parent.parent is None:
                if n == n.parent.left:
                    self._right_rotate(n.parent)
                else:
                    self._left_rotate(n.parent)
            elif n == n.parent.left and n.parent == n.parent.parent.left:
                self._right_rotate(n.parent.parent)
                self._right_rotate(n.parent)
            elif n == n.parent.right and n.parent == n.parent.parent.right:
                self._left_rotate(n.parent.parent)
                self._left_rotate(n.parent)
            elif n == n.parent.right and n.parent == n.parent.parent.left:
                self._left_rotate(n.parent)
                self._right_rotate(n.parent)
            else:
                self._right_rotate(n.parent)
                self._left_rotate(n.parent)

    def insert(self, key, value):
        new_node = Node(key, value)
        y = None
        x = self.root

        while x is not None:
            y = x
            if new_node.key < x.key:
                x = x.left
            elif new_node.key > x.key:
                x = x.right
            else:
                # Key already exists, just update value and splay
                x.value = value
                self.splay(x)
                return

        new_node.parent = y
        if y is None:
            self.root = new_node
        elif new_node.key < y.key:
            y.left = new_node
        else:
            y.right = new_node

        self.splay(new_node)

    def search(self, key):
        x = self.root
        while x is not None:
            if key < x.key:
                x = x.left
            elif key > x.key:
                x = x.right
            else:
                self.splay(x)
                return x.value
        return None


def fibonacci_splay(n, tree):
    if n <= 1:
        return n

    val = tree.search(n)
    if val is not None:
        return val

    val = fibonacci_splay(n - 1, tree) + fibonacci_splay(n - 2, tree)
    tree.insert(n, val)
    return val


if __name__ == "__main__":
    ns = list(range(0, 951, 50))
    lru_times = []
    splay_times = []

    print(f"{'n':<10}{'LRU Cache Time (s)':<20}{'Splay Tree Time (s)':<20}")
    print("-" * 50)

    for n in ns:
        fibonacci_lru.cache_clear()
        time_lru = timeit.timeit(lambda: fibonacci_lru(n), number=10) / 10

        tree = SplayTree()
        time_splay = timeit.timeit(lambda: fibonacci_splay(n, tree), number=10) / 10

        lru_times.append(time_lru)
        splay_times.append(time_splay)

        print(f"{n:<10}{time_lru:<20.8f}{time_splay:<20.8f}")

    plt.figure(figsize=(10, 6))
    plt.plot(ns, lru_times, label="LRU Cache", marker="o")
    plt.plot(ns, splay_times, label="Splay Tree", marker="s")
    plt.xlabel("Число Фібоначчі (n)")
    plt.ylabel("Середній час виконання (секунди)")
    plt.title("Порівняння часу виконання LRU Cache та Splay Tree")
    plt.legend()
    plt.grid(True)
    plt.savefig(
        "D:\\Education\\GoIT\\Neoversity\\Tier1\\Algorithms2\\hw-07\\goit-algo2-hw-07\\docs\\fibonacci_comparison.png"
    )
    plt.show()
