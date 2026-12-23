import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from events4 import make_events4
from features import EWStats, HashedRates, ExactRates, Featurizer
from exact4 import ew_mean_m2_from_scratch, rate_from_scratch, slot_of


def test_ewstats_matches_explicit_weighted_sum():
    rng = random.Random(1)
    xs = [rng.gauss(3.0, 0.6) for _ in range(400)]
    alpha = 0.01
    st = EWStats(alpha, xs[0])
    for k in range(len(xs)):
        st.update(xs[k])
        if k in (0, 1, 5, 50, 399):
            m1, m2 = ew_mean_m2_from_scratch(xs[: k + 1], alpha)
            assert abs(st.m1 - m1) < 1e-9
            assert abs(st.m2 - m2) < 1e-9


def test_ewstats_zscore_uses_state_before_update():
    st = EWStats(0.05, 3.0)
    st.update(3.0)
    z = st.z(3.0)
    assert abs(z) < 1e-9
    z2 = st.z(5.0)
    assert z2 > 1.0


def test_ewstats_tracks_a_level_shift():
    st = EWStats(0.02, 1.0)
    for _ in range(500):
        st.update(1.0)
    for _ in range(500):
        st.update(4.0)
    assert abs(st.m1 - 4.0) < 0.01


def test_hashed_rate_equals_scratch_when_no_collisions():
    users = [3, 17, 17, 40, 3, 17, 99, 40, 17]
    ts = [0.5, 1.0, 1.7, 2.0, 3.5, 4.0, 4.1, 9.0, 12.0]
    tau = 30.0
    hr = HashedRates(20, tau)
    slots = [slot_of(u, 20) for u in set(users)]
    assert len(set(slots)) == len(slots)
    seen = {}
    for u, t in zip(users, ts):
        got = hr.read_then_add(u, t)
        past = seen.get(u, [])
        want = rate_from_scratch(past, t, tau)
        assert abs(got - want) < 1e-9
        seen.setdefault(u, []).append(t)


def test_exact_rates_equal_scratch_on_a_real_stream():
    ev = make_events4(4000, seed=3, users=200)
    tau = 30.0
    ex = ExactRates(tau)
    seen = {}
    for e in ev:
        got = ex.read_then_add(e["user"], e["arrival_time"])
        want = rate_from_scratch(seen.get(e["user"], []), e["arrival_time"], tau)
        assert abs(got - want) < 1e-9
        seen.setdefault(e["user"], []).append(e["arrival_time"])


def test_collisions_only_add_to_the_rate():
    tau = 30.0
    hr = HashedRates(4, tau)
    ex = ExactRates(tau)
    rng = random.Random(8)
    t = 0.0
    for _ in range(3000):
        t += rng.expovariate(10.0)
        u = rng.randrange(200)
        a = hr.read_then_add(u, t)
        b = ex.read_then_add(u, t)
        assert a >= b - 1e-9


def test_table_memory_is_fixed():
    hr = HashedRates(14, 30.0)
    assert len(hr.vals) == 2 ** 14
    for u in range(100000):
        hr.read_then_add(u, float(u) * 0.01)
    assert len(hr.vals) == 2 ** 14
    assert len(hr.last) == 2 ** 14


def test_decay_halves_after_half_life():
    tau = 30.0
    hr = HashedRates(10, tau)
    hr.read_then_add(5, 0.0)
    v = hr.read_then_add(5, tau * math.log(2.0))
    assert abs(v - 0.5) < 1e-9


def test_featurizer_exact_and_hashed_have_same_stats_part():
    ev = make_events4(3000, seed=2, users=1000)
    fa = Featurizer(14, 30.0, 0.002, exact=False)
    fb = Featurizer(14, 30.0, 0.002, exact=True)
    for e in ev:
        xa = fa.make(e)
        xb = fb.make(e)
        assert abs(xa[0] - xb[0]) < 1e-12
        assert abs(xa[1] - xb[1]) < 1e-12
        assert xa[2] >= xb[2] - 1e-9
