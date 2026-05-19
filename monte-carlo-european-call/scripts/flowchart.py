"""Render outputs/flowchart.png using matplotlib (mmdc-free fallback).

Produces the same logic flowchart described by the Mermaid source in report.md.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patches as patches
import matplotlib.pyplot as plt

OUTPUTS = Path(__file__).resolve().parent.parent / "outputs"

STEPS = [
    ("Input parameters\nS₀, K, T, r, σ, N", "parallelogram"),
    ("Generate N standard normal\nsamples  Z₁, …, Z_N ~ N(0,1)", "rect"),
    ("Compute terminal prices\nS_T,i = S₀·exp((r − σ²/2)T + σ√T·Zᵢ)", "rect"),
    ("Compute payoffs\nPᵢ = max(S_T,i − K, 0)", "rect"),
    ("Average payoffs\nP̄ = (1/N)·Σ Pᵢ", "rect"),
    ("Discount to present value\nĉ = e^(−rT)·P̄", "rect"),
    ("Output\nMC price ĉ  +  standard error", "parallelogram"),
]


def draw() -> None:
    fig, ax = plt.subplots(figsize=(7.5, 11.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.axis("off")

    box_w, box_h = 6.4, 1.25
    gap = 0.55
    x_center = 5.0
    y = 13.0

    for idx, (text, shape) in enumerate(STEPS):
        x_left = x_center - box_w / 2
        if shape == "parallelogram":
            skew = 0.55
            pts = [
                (x_left + skew, y - box_h),
                (x_left + box_w, y - box_h),
                (x_left + box_w - skew, y),
                (x_left, y),
            ]
            poly = patches.Polygon(
                pts, closed=True, facecolor="#FFE3A3", edgecolor="#7A5A00", linewidth=1.6
            )
            ax.add_patch(poly)
        else:
            rect = patches.FancyBboxPatch(
                (x_left, y - box_h),
                box_w,
                box_h,
                boxstyle="round,pad=0.02,rounding_size=0.18",
                facecolor="#CFE8FF",
                edgecolor="#1F4E79",
                linewidth=1.6,
            )
            ax.add_patch(rect)

        ax.text(
            x_center,
            y - box_h / 2,
            text,
            ha="center",
            va="center",
            fontsize=11,
            color="#111111",
        )

        # Arrow down to next step (unless this is the last step)
        if idx < len(STEPS) - 1:
            ax.annotate(
                "",
                xy=(x_center, y - box_h - gap + 0.05),
                xytext=(x_center, y - box_h),
                arrowprops=dict(arrowstyle="-|>", linewidth=1.4, color="#1F4E79"),
            )

        y -= box_h + gap

    ax.set_title(
        "Logic Flowchart — Monte Carlo European Call Pricing",
        fontsize=12,
        pad=10,
    )

    OUTPUTS.mkdir(parents=True, exist_ok=True)
    out = OUTPUTS / "flowchart.png"
    fig.savefig(out, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"  -> wrote {out}")


if __name__ == "__main__":
    draw()
