"""Exact valuation-line illustration for the Carlitz Galois proof."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Serif', 'font.size': 11,
    'axes.spines.top': False, 'axes.spines.right': False,
    'pdf.fonttype': 42, 'ps.fonttype': 42,
})
tau = np.linspace(0.65, 4.0, 401)
fig, ax = plt.subplots(figsize=(8.4, 4.9), layout='constrained')
for j in range(2, 6):
    ax.plot(tau, np.full_like(tau, j), color='#315b7c', lw=1.8)
    ax.text(0.68, j + 0.08, rf'$j={j}$', color='#315b7c', fontsize=10)
ax.plot(tau, 1 + tau, color='#b34b2e', lw=2.5,
        label=r'Moving value $1+\tau$')
for d in range(1, 5):
    ax.scatter([d], [1+d], s=62, facecolor='white', edgecolor='#b34b2e',
               linewidth=1.9, zorder=5)
    ax.annotate(rf'$d={d}$', (d, 1+d), xytext=(9, -20),
                textcoords='offset points', fontsize=10, color='#7d321e')
ax.set_xlim(0.6, 4.18)
ax.set_ylim(1.45, 5.5)
ax.set_xticks([1, 2, 3, 4])
ax.set_yticks([2, 3, 4, 5])
ax.set_xlabel(r'$\tau=1/v(q)$, with $v(11)=1$')
ax.set_ylabel(r'Normalized root valuation $v(z)/v(q)$')
ax.set_title(r'Carlitz pair quotient: $n=12$, $p=11$, $r=1$, $m=5$',
             fontsize=13, pad=14)
ax.grid(axis='x', color='#bfc7ce', linestyle=':', linewidth=0.8)
ax.legend(loc='upper left', frameon=False, bbox_to_anchor=(0.0, 0.99))
fig.savefig(OUT / 'carlitz_moving_valuations.pdf')
fig.savefig(OUT / 'carlitz_moving_valuations.png', dpi=190)
plt.close(fig)
