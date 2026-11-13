"""Render the README results figure (light + dark) from Work/policy/runs_results.csv.

Usage (from repo root):  python docs/make_figure.py
Writes docs/assets/plr_vs_baseline-{light,dark}.png.
"""
import os

import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROOT, "Work", "policy", "runs_results.csv")
OUT = os.path.join(ROOT, "docs", "assets")

THEMES = {
    "light": dict(surface="#fcfcfb", ink="#0b0b0b", ink2="#52514e", grid="#e4e3df",
                  base="#2a78d6", plr="#eb6834", pair="#c9c8c2"),
    "dark": dict(surface="#0d1117", ink="#f0efec", ink2="#c3c2b7", grid="#30363d",
                 base="#3987e5", plr="#d95926", pair="#484f58"),
}


def load():
    df = pd.read_csv(CSV, encoding="utf-8-sig")
    # The 30-seed paired study: 100k steps, 50 eval episodes per run.
    df = df[(df.total_timesteps == 100000) & (df.eval_episodes == 50)]
    base = df[df.replay_resample_prob == -1].set_index("seed").mean_eval_return.sort_index()
    plr = df[df.replay_resample_prob == 0.75].set_index("seed").mean_eval_return.sort_index()
    return base, plr


def render(base, plr, t):
    diff = (plr - base).sort_values()
    p = stats.ttest_rel(plr, base).pvalue
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw={"width_ratios": [1, 1.5]},
                                   facecolor=t["surface"])
    for ax in (ax1, ax2):
        ax.set_facecolor(t["surface"])
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color(t["grid"])
        ax.tick_params(colors=t["ink2"], length=0)
        ax.grid(axis="y", color=t["grid"], linewidth=0.8)
        ax.set_axisbelow(True)

    # Left: paired slope chart, one line per seed.
    for s in base.index:
        ax1.plot([0, 1], [base[s], plr[s]], color=t["pair"], linewidth=1.2, zorder=1)
    ax1.scatter([0] * len(base), base, s=42, color=t["base"], edgecolor=t["surface"], linewidth=2, zorder=2)
    ax1.scatter([1] * len(plr), plr, s=42, color=t["plr"], edgecolor=t["surface"], linewidth=2, zorder=2)
    for x, series, color in ((0, base, t["base"]), (1, plr, t["plr"])):
        ax1.plot([x - 0.18, x + 0.18], [series.mean()] * 2, color=color, linewidth=3, solid_capstyle="round")
        ax1.text(x + (0.22 if x else -0.22), series.mean(), f"{series.mean():.1f}", color=t["ink"],
                 ha="left" if x else "right", va="center", fontweight="bold")
    ax1.set_xticks([0, 1], ["No replay", "PLR (p=0.75)"], color=t["ink"])
    ax1.set_xlim(-0.6, 1.6)
    ax1.set_ylabel("Mean eval return (50 episodes)", color=t["ink2"])
    ax1.set_title("Every seed, both conditions", color=t["ink"], loc="left", fontweight="bold")

    # Right: per-seed improvement, sorted.
    colors = [t["plr"] if d > 0 else t["base"] for d in diff]
    ax2.bar(range(len(diff)), diff, color=colors, width=0.72)
    ax2.axhline(0, color=t["ink2"], linewidth=1)
    ax2.set_xticks([])
    ax2.set_xlabel("Seeds, sorted by improvement", color=t["ink2"])
    ax2.set_ylabel("PLR − no replay (eval return)", color=t["ink2"])
    ax2.set_title(f"PLR wins on {(diff > 0).sum()} of {len(diff)} seeds  ·  paired t-test p = {p:.3f}",
                  color=t["ink"], loc="left", fontweight="bold")

    fig.tight_layout(w_pad=3)
    return fig


def main():
    base, plr = load()
    os.makedirs(OUT, exist_ok=True)
    for name, theme in THEMES.items():
        fig = render(base, plr, theme)
        fig.savefig(os.path.join(OUT, f"plr_vs_baseline-{name}.png"), dpi=200, facecolor=theme["surface"])
        plt.close(fig)


if __name__ == "__main__":
    main()
