"""Plot the loss curve from a MiniMind training log.

Usage: python plot_loss.py results/run01_tiny_pretrain.log results/run01_loss.png
"""
import math
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

log_path, out_path = sys.argv[1], sys.argv[2]
pat = re.compile(r"\((\d+)/(\d+)\), loss: ([\d.]+)")
steps, losses = [], []
for line in open(log_path, errors="ignore"):
    m = pat.search(line)
    if m:
        steps.append(int(m.group(1)))
        losses.append(float(m.group(3)))

plt.figure(figsize=(7, 4))
plt.plot(steps, losses, label="training loss")
plt.axhline(math.log(6400), color="gray", ls="--", label="random guess: ln(6400)")
plt.xlabel("step")
plt.ylabel("loss")
plt.legend()
plt.title(f"{log_path.split('/')[-1]}")
plt.tight_layout()
plt.savefig(out_path, dpi=150)
print(f"{len(steps)} points, first loss {losses[0]:.2f}, last loss {losses[-1]:.2f}")
