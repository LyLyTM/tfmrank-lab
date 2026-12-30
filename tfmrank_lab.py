"""Exact-Fraction audit of the TFM-Rank abstract (arXiv:2612.46070).

Abstract-only audit: every number below is taken from the abstract of
Maojun Sun, Yancheng Yuan, Binyan Jiang, Ruijian Han, Jian Huang
(submitted 29 Dec 2026). No original experiment is reproduced; the
functions only recompute what the reported aggregates do and do not
imply, using exact rational arithmetic.
"""

from fractions import Fraction

BENCHMARKS = 8
CONTEXT_BUDGETS = 7
CONFIGURATIONS = 28
NDCG_FULL = Fraction(7167, 10000)   # TFM-Rank mean NDCG@10
NDCG_LITE = Fraction(7082, 10000)   # TFM-Rank Lite mean NDCG@10
SPEEDUP_FULL = Fraction(73, 10)     # 7.3x vs per-query retrieval
SPEEDUP_LITE = Fraction(487, 10)    # 48.7x vs per-query retrieval
TIMED_QUERIES = 160                 # queries in the TabPFN-3.5 timing


def grid_cells():
    """Benchmark x context-budget cells behind the reported means."""
    return BENCHMARKS * CONTEXT_BUDGETS


def config_cells():
    """Config-cell evaluations if every configuration ran every cell."""
    return CONFIGURATIONS * grid_cells()


def lite_gap():
    """Absolute NDCG@10 gap between full and Lite."""
    return NDCG_FULL - NDCG_LITE


def lite_gap_relative():
    """Gap as a fraction of the full model's score."""
    return lite_gap() / NDCG_FULL


def lite_retention():
    """Fraction of the full score that Lite keeps."""
    return NDCG_LITE / NDCG_FULL


def gap_headroom_share():
    """Gap as a share of the full model's remaining headroom to 1.0."""
    return lite_gap() / (1 - NDCG_FULL)


def gap_concentration(units):
    """Per-unit deficit if the whole mean gap sat in one of `units`.

    The abstract reports only the mean, so the 0.0085 gap is equally
    consistent with a uniform small deficit and with one benchmark
    (x8), one context budget (x7) or one grid cell (x56) carrying
    the entire difference while everything else ties.
    """
    return lite_gap() * units


def lite_vs_full_speed():
    """How many times faster Lite is than the full variant."""
    return SPEEDUP_LITE / SPEEDUP_FULL


def time_fraction(speedup):
    """Wall time as a fraction of the per-query-retrieval baseline."""
    return Fraction(1, 1) / speedup


def extra_baseline_saving():
    """Baseline-time share Lite saves beyond the full variant.

    The 6.67x speed ratio between variants sounds large, but in
    units of the original baseline it is the difference between
    spending 13.70% and 2.05% of baseline time.
    """
    return time_fraction(SPEEDUP_FULL) - time_fraction(SPEEDUP_LITE)


def query_equivalents(speedup, queries=TIMED_QUERIES):
    """Baseline query-equivalents of time to rank `queries` queries."""
    return Fraction(queries, 1) / speedup


def rounding_units():
    """Gap measured in units of the 4-decimal printing resolution."""
    return lite_gap() / Fraction(1, 10000)


def amortized_speedup(queries, prep_query_equiv, marginal_speedup):
    """Toy amortisation: fixed offline prep + per-query marginal cost.

    If a method needs `prep_query_equiv` baseline-query-equivalents of
    offline preparation (clustering, compression, adapter training)
    before serving, its effective speedup over `queries` queries is
    queries / (prep + queries / marginal_speedup). The abstract's
    speedups are measured on one 160-query batch and do not state
    whether offline preparation is included, so the same marginal
    speedup implies very different effective speedups at other batch
    sizes or prep costs.
    """
    total = Fraction(prep_query_equiv) + Fraction(queries, 1) / marginal_speedup
    return Fraction(queries, 1) / total
