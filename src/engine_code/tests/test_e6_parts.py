import math
import random
from e6_countmin import CountMin
from e6_bloom import Bloom
from e6_ddsketch import DDSketch
from e6_windows import TumblingWindows
from e6_events4 import make_events4
from e6_engine import Engine, DEFAULTS
from e6_harness import run_stream, helper_for, score_rows, score_variant, probe_absent, engine_size
from e6_seedhash import slot


def test_copied_hash_matches_known_values():
    got = [slot(k, 1001, 997) for k in (1, 2, 3, 12345, 99999)]
    assert got == [690, 13, 392, 802, 93]


def test_countmin_copy_never_undercounts():
    rng = random.Random(1)
    cm = CountMin(256, 3, 5)
    exact = {}
    for _ in range(5000):
        k = rng.randrange(400)
        cm.add(k)
        exact[k] = exact.get(k, 0) + 1
    for k in exact:
        assert cm.estimate(k) >= exact[k]


def test_bloom_copy_has_no_false_negatives():
    b = Bloom(4096, 5, 3)
    for i in range(300):
        b.add(i)
    for i in range(300):
        assert b.contains(i)


def test_ddsketch_copy_within_relative_error():
    rng = random.Random(2)
    dd = DDSketch(0.01)
    xs = [rng.lognormvariate(3.0, 0.6) for _ in range(5000)]
    for x in xs:
        dd.add(x)
    xs.sort()
    for q in (0.5, 0.9, 0.99):
        true = xs[int(q * (len(xs) - 1))]
        assert abs(dd.quantile(q) - true) / true <= 0.0101


def test_tumbling_copy_counts_late_events():
    tw = TumblingWindows(10.0, 0.0)
    tw.add(1.0, 1.0)
    tw.add(25.0, 1.0)
    tw.add(2.0, 1.0)
    assert tw.late == 1


def test_rescore_equals_live_score_without_drift():
    ev = make_events4(8000, seed=2, users=3000)
    h = helper_for(2)
    rows = run_stream(Engine({}, h), ev, 30.0)
    a = score_rows(rows, 2000, len(rows), DEFAULTS)
    b = score_variant(rows, 2000, len(rows), DEFAULTS, "band", h)
    assert a["cost"] == b["cost"] and a["caught"] == b["caught"]


def test_absent_probe_is_clean_with_big_tables_and_dirty_with_tiny_ones():
    ev = make_events4(6000, seed=2, users=3000)
    big = Engine({"cm_w": 8192, "bloom_m": 16384}, None)
    tiny = Engine({"cm_w": 8, "bloom_m": 64}, None)
    run_stream(big, ev, None)
    run_stream(tiny, ev, None)
    pb = probe_absent(big, 500)
    pt = probe_absent(tiny, 500)
    assert pb["count_overestimated_pct"] < 2.0
    assert pt["count_overestimated_pct"] > 50.0
    assert pt["bloom_false_positive_pct"] > pb["bloom_false_positive_pct"]


def test_helper_is_right_about_r_of_the_time():
    h = helper_for(1, 0.95)
    for i in range(20000):
        h.truth[i] = (i % 7 == 0)
    ok = sum(1 for i in range(20000) if h(i) == h.truth[i])
    assert 0.94 < ok / 20000 < 0.96


def test_engine_memory_scales_with_table_size_not_stream_length():
    ev = make_events4(12000, seed=2, users=3000)
    small = Engine({"cm_w": 256}, None)
    big = Engine({"cm_w": 4096}, None)
    run_stream(small, ev, 30.0)
    run_stream(big, ev, 30.0)
    assert engine_size(big) > 2.0 * engine_size(small)
