from crypticloom.generator import generate_seed
from crypticloom.data import WEB3_FEATURES


def test_seed_is_reproducible():
    first = generate_seed(seed=101)
    second = generate_seed(seed=101)
    assert first == second


def test_web3_bias_sticks_to_web3_features():
    seed = generate_seed(insist_web3=True, seed=202)
    assert seed.feature in WEB3_FEATURES
