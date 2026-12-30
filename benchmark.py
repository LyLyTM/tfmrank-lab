"""Print the audit tables for tfmrank-lab (exact Fraction arithmetic)."""

from fractions import Fraction

import tfmrank_lab as lab


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


def main():
    print("== Grid behind the means ==")
    print(f"benchmarks x budgets = {lab.BENCHMARKS} x {lab.CONTEXT_BUDGETS}"
          f" = {lab.grid_cells()} cells")
    print(f"configurations = {lab.CONFIGURATIONS}; config-cells if full grid"
          f" = {lab.config_cells()}")

    print("\n== Full vs Lite accuracy ==")
    print(f"NDCG@10 full {float(lab.NDCG_FULL):.4f}  Lite {float(lab.NDCG_LITE):.4f}")
    print(f"gap = {lab.lite_gap()} = {float(lab.lite_gap()):.4f}"
          f" ({pct(lab.lite_gap_relative())} relative,"
          f" Lite keeps {pct(lab.lite_retention())})")
    print(f"gap = {pct(lab.gap_headroom_share())} of full model's headroom to 1.0")
    print(f"gap = {lab.rounding_units()} units of 4-decimal rounding")
    for label, units in (("one benchmark", lab.BENCHMARKS),
                         ("one context budget", lab.CONTEXT_BUDGETS),
                         ("one grid cell", lab.grid_cells())):
        d = lab.gap_concentration(units)
        print(f"if concentrated in {label}: deficit {float(d):.4f}, ties elsewhere")

    print("\n== Speed (160 queries, TabPFN-3.5) ==")
    for label, sp in (("full", lab.SPEEDUP_FULL), ("Lite", lab.SPEEDUP_LITE)):
        print(f"{label}: {float(sp):.1f}x -> {pct(lab.time_fraction(sp))} of baseline time,"
              f" {float(lab.query_equivalents(sp)):.2f} query-equivalents per 160")
    print(f"Lite/full speed ratio = {lab.lite_vs_full_speed()}"
          f" ~ {float(lab.lite_vs_full_speed()):.2f}x")
    print(f"extra baseline time Lite saves beyond full:"
          f" {pct(lab.extra_baseline_saving())} of baseline")

    print("\n== Toy amortisation of offline preparation ==")
    print("effective speedup if prep costs P baseline-query-equivalents")
    print(f"{'queries':>8} {'P=0':>8} {'P=16':>8} {'P=160':>8} {'P=1600':>8}")
    for q in (16, 160, 1600, 16000):
        row = [lab.amortized_speedup(q, p, lab.SPEEDUP_FULL)
               for p in (0, 16, 160, 1600)]
        print(f"{q:>8} " + " ".join(f"{float(r):>7.2f}x" for r in row))


if __name__ == "__main__":
    main()
