import numpy as np

from physims.sims.doublePendulum import energy, simulate


def test_energy_is_conserved():
    _, y = simulate()
    e = energy(y)
    max_energy_drift = np.max(np.abs(e - e[0]))
    assert max_energy_drift < 1e-5, "Energy drift too large"
