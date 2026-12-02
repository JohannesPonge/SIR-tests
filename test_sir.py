import numpy as np
import pytest

import sir

# (infection rate, recovery rate) pairs: the model's own settings plus a few
# others, so the checks don't depend on one particular choice of parameters.
RATES = [
    (sir.BETA, sir.GAMMA),
    (0.05, 0.1),  # R0 = 0.5
    (0.3, 0.1),  # R0 = 3
    (2.0, 0.05),  # R0 = 40
]


@pytest.mark.parametrize("beta, gamma", RATES)
def test_susceptible_infected_and_recovered_always_add_up_to_total_population(beta, gamma):
    _, (s, i, r) = sir.simulate(beta, gamma)
    np.testing.assert_allclose(s + i + r, sir.N)


@pytest.mark.parametrize("beta, gamma", RATES)
def test_no_group_ever_becomes_negative(beta, gamma):
    _, (s, i, r) = sir.simulate(beta, gamma)
    assert s.min() >= 0
    assert i.min() >= 0
    assert r.min() >= 0


@pytest.mark.parametrize("beta, gamma", [(0.05, 0.1), (0.09, 0.1)])
def test_infection_dies_out_when_r0_is_below_one(beta, gamma):
    assert beta / gamma < 1
    _, (_, i, _) = sir.simulate(beta, gamma)
    # The number infected never grows beyond the starting cases...
    assert i.max() <= sir.I0
    # ...and has shrunk to well below one person by the last day.
    assert i[-1] < 0.5
