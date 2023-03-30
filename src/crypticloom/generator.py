"""Core logic for assembling Cryptic Loom seeds."""
from dataclasses import dataclass
from typing import Iterable, Optional
import random

from .data import (
    CREDO_LINES,
    CONSTRAINTS,
    MODALITIES,
    PROJECT_CATEGORIES,
    WEB2_FEATURES,
    WEB3_FEATURES,
)


@dataclass
class ProjectSeed:
    """A brief description of a solo experiment."""

    category: str
    modality: str
    feature: str
    constraint: str
    credo: str
    tone: str


def _choose_one(rng: random.Random, choices: Iterable[str]) -> str:
    return rng.choice(list(choices))


def generate_seed(
    tone: Optional[str] = None,
    insist_web3: bool = False,
    seed: Optional[int] = None,
) -> ProjectSeed:
    rng = random.Random(seed)

    category = _choose_one(rng, PROJECT_CATEGORIES)
    modality = _choose_one(rng, MODALITIES)
    feature_pool = WEB3_FEATURES if insist_web3 else WEB2_FEATURES + WEB3_FEATURES
    feature = _choose_one(rng, feature_pool)
    constraint = _choose_one(rng, CONSTRAINTS)
    credo = _choose_one(rng, CREDO_LINES)
    tone = tone or _choose_one(rng, ["methodical", "playful", "stubborn", "calm"])  # noqa: E501

    return ProjectSeed(
        category=category,
        modality=modality,
        feature=feature,
        constraint=constraint,
        credo=credo,
        tone=tone,
    )
