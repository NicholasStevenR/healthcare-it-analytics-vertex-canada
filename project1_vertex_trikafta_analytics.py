"""
Vertex Pharmaceuticals Canada - Project 1: Trikafta/Kaftrio Eligible Patients & FEV1 Stability SPC
Seed: 142
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(142)
n_pts = 24
months = np.arange(1, n_pts + 1)

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

# --- XmR Chart: Trikafta Eligible Patients on Therapy/month ---
xbar = 284.2
scale = 34
data_xmr = rng.normal(xbar, scale * 0.45, n_pts)
data_xmr = np.clip(data_xmr, xbar - scale * 0.8, xbar + scale * 0.8)
# OOC: [3]=384.2 (HC approval+CF Canada funding), [12]=184.2 (COVID CF clinic), [20]=384.8 (label expansion)
data_xmr[3]  = 384.2
data_xmr[12] = 184.2
data_xmr[20] = 384.8

mr = np.abs(np.diff(data_xmr))
mr_bar = mr.mean()
sigma = mr_bar / 1.128
ucl_xmr = xbar + 3 * sigma
lcl_xmr = xbar - 3 * sigma

# --- p-Chart: 12-Month FEV1 Stability or Improvement ---
pbar = 0.884
n_p = 250
data_p = rng.normal(pbar, 0.016, n_pts)
data_p = np.clip(data_p, pbar - 0.04, pbar + 0.04)
# OOC: [4]=0.784 (COVID CF clinic suspension), [13]=0.984 (Vertex CF One adherence), [21]=0.804 (next-gen pipeline uncertainty)
data_p[4]  = 0.784
data_p[13] = 0.984
data_p[21] = 0.804

sigma_p = np.sqrt(pbar * (1 - pbar) / n_p)
ucl_p = pbar + 3 * sigma_p
lcl_p = pbar - 3 * sigma_p

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in axes:
    ax.set_facecolor(LGREY)

def ooc_mask(vals, ucl, lcl):
    return (vals > ucl) | (vals < lcl)

# Plot 1: XmR
ax = axes[0]
ax.plot(months, data_xmr, color=BLUE, marker='o', ms=5, lw=1.6, zorder=3)
ax.axhline(xbar,    color=TEAL,   lw=1.4, ls='--', label=f'X-bar={xbar:.1f}')
ax.axhline(ucl_xmr, color=ORANGE, lw=1.2, ls='--', label=f'UCL={ucl_xmr:.1f}')
ax.axhline(lcl_xmr, color=ORANGE, lw=1.2, ls='--', label=f'LCL={lcl_xmr:.1f}')
mask = ooc_mask(data_xmr, ucl_xmr, lcl_xmr)
ax.scatter(months[mask], data_xmr[mask], color=RED, s=60, zorder=5)
ax.set_title("Trikafta Eligible CF Patients on Therapy (XmR)", fontsize=11, color=BLUE, fontweight='bold')
ax.set_xlabel("Month", fontsize=9)
ax.set_ylabel("Active Patients", fontsize=9)
ax.legend(fontsize=7.5)
ax.grid(True, alpha=0.3)

# Plot 2: p-chart
ax = axes[1]
ax.plot(months, data_p, color=BLUE, marker='o', ms=5, lw=1.6, zorder=3)
ax.axhline(pbar,  color=TEAL,   lw=1.4, ls='--', label=f'p-bar={pbar:.3f}')
ax.axhline(ucl_p, color=ORANGE, lw=1.2, ls='--', label=f'UCL={ucl_p:.3f}')
ax.axhline(lcl_p, color=ORANGE, lw=1.2, ls='--', label=f'LCL={lcl_p:.3f}')
mask_p = ooc_mask(data_p, ucl_p, lcl_p)
ax.scatter(months[mask_p], data_p[mask_p], color=RED, s=60, zorder=5)
ax.set_title("12-Month FEV1 Stability or Improvement Rate (p-chart)", fontsize=11, color=BLUE, fontweight='bold')
ax.set_xlabel("Month", fontsize=9)
ax.set_ylabel("FEV1 Stability Rate", fontsize=9)
ax.legend(fontsize=7.5)
ax.grid(True, alpha=0.3)

plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p1.png")
plt.savefig(out, dpi=150, bbox_inches='tight')
plt.close()
print(f"Saved: {out}")
