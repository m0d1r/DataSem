import csv
from pathlib import Path

import matplotlib.pyplot as plt

RESULTS = Path(__file__).parent / "results"


def plot_results():
    groups = {}
    with (RESULTS / "times.csv").open(encoding="utf-8-sig") as file:
        rows = csv.reader(file, delimiter=";")
        next(rows)
        for name, n, normal, binary in rows:
            groups.setdefault(name, []).append((int(n), float(normal), float(binary)))

    for index, (name, points) in enumerate(groups.items(), 1):
        sizes, normal, binary = zip(*points)
        fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
        ax.plot(sizes, normal, "o-", color="#175596", label="Обычные вставки")
        ax.plot(sizes, binary, "s--", color="#bd461b", label="С двоичным поиском")
        ax.set_title(name, loc="left", weight="bold", pad=12)
        ax.set_xlabel("Размер списка, n")
        ax.set_ylabel("Время, мс")
        ax.set_ylim(bottom=0)
        ax.grid(alpha=0.25)
        ax.legend(frameon=False)
        fig.savefig(RESULTS / f"case_{index}.png", dpi=160)
        plt.close(fig)


if __name__ == "__main__":
    plot_results()
