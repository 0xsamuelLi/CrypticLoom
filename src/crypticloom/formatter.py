"""Helper utilities for rendering seeds."""
from .generator import ProjectSeed


def format_as_story(seed: ProjectSeed) -> str:
    return (
        f"Today I carve out a {seed.category} mini-project. "
        f"It will take the shape of a {seed.modality}, centered on {seed.feature}. "
        f"I remind myself to honor the {seed.constraint} frame, trusting the credo '{seed.credo}'. "
        f"The tone is {seed.tone}, and I aim for a clean diary note after the first sprint."
    )
