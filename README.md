# Cryptic Loom

Cryptic Loom is a solo creative workshop that spins up guided project seeds. The generator mixes personal productivity cues with both web2 and web3 inspirations so I can sketch out a new idea whenever I get a few spare minutes.

## Goals
- keep the generator lightweight so I can run it locally without fuss
- provide a mix of tool, trading, bot, and AI prompts that mimic real solo work
- log small experiments in documents so the scratchpad keeps growing with stories and lessons

## Workflow
1. Tweak the prompt weights when I need a web2 prototype versus a web3 experiment.
2. Jot down notes or follow-up steps right in the workspace.
3. Use the CLI to pull together context, desired features, and challenge notes for a fresh project brief.

## Getting started
```bash
python -m crypticloom --help
```

The CLI prints a short journal-style brief that lists the category, modality, feature focus, constraints, credo, and tone. I keep refining the data under `src/crypticloom/data.py` as I experiment with new prompt mixes.

The README will grow with each sprint as the generator becomes more expressive.
