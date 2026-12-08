import random

import backtest_ledger as bl


def test_bh_matches_hand_computation():
    out = bl.bh([0.01, 0.04, 0.03, 0.20, None], q=0.10)
    assert abs(out[0][0] - 0.04) < 1e-12          # 0.01 * 4 / 1, capped by the running minimum
    assert [ok for _, ok in out] == [True, True, True, False, False]
    assert out[4] == (None, False)
    # p = 0.04 at rank 3 of 4: 0.04 * 4 / 3 = 0.0533; monotone step keeps rank 2 (0.03 * 4 / 2 = 0.06) at 0.0533
    assert abs(out[1][0] - 0.04 * 4 / 3) < 1e-12 and abs(out[2][0] - 0.04 * 4 / 3) < 1e-12


def test_permutation_detects_a_real_shift_and_not_noise():
    rng = random.Random(1)
    a = [rng.gauss(0.3, 0.2) for _ in range(60)]
    b = [rng.gauss(0.0, 0.2) for _ in range(60)]
    assert bl.permutation_p(a, b, shuffles=500) < 0.01
    c = [rng.gauss(0.0, 0.2) for _ in range(60)]
    assert bl.permutation_p(b, c, shuffles=500) > 0.05
    assert bl.permutation_p(a[:5], b) is None


def test_z_p():
    assert abs(bl.z_p(1.96) - 0.05) < 0.001 and bl.z_p(None) is None
