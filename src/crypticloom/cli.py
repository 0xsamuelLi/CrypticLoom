"""Command-line glue for Cryptic Loom."""
import argparse
from typing import Optional

from .formatter import format_as_story
from .generator import ProjectSeed, generate_seed


def format_seed(seed: ProjectSeed) -> str:
    lines = [
        f"Category: {seed.category}",
        f"Modality: {seed.modality}",
        f"Feature focus: {seed.feature}",
        f"Constraint reminder: {seed.constraint}",
        f"Credo: {seed.credo}",
        f"Tone: {seed.tone}",
    ]
    return "\n".join(lines)


def build_parser(parser: Optional[argparse.ArgumentParser] = None) -> argparse.ArgumentParser:
    parser = parser or argparse.ArgumentParser(description="Spin up creative project seeds.")
    parser.add_argument("--web3", action="store_true", help="Bias the seed toward web3 experiments.")
    parser.add_argument("--tone", help="Lock the tone for the short journal note.")
    parser.add_argument("--seed", type=int, help="Reproduce the same seed by providing a numeric value.")
    parser.add_argument("--story", action="store_true", help="Return a prose-style journal entry.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    project_seed = generate_seed(tone=args.tone, insist_web3=args.web3, seed=args.seed)
    if args.story:
        print(format_as_story(project_seed))
    else:
        print(format_seed(project_seed))


if __name__ == "__main__":
    main()
