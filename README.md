# ShortyStorys Generator

> RLM-powered horror story generator for YouTube narration.

**Status:** Stale — Built and functional, but the @ShortyStorys YouTube channel never launched. Uses RLM (Recursive Language Models) for structured story generation.

**RLM-powered horror story generator for YouTube narration**

Built for [@ShortyStorys](https://youtube.com/@ShortyStorys) using [Recursive Language Models (RLM)](https://github.com/alexzhang13/rlm) - the cutting-edge inference paradigm that enables LLMs to recursively decompose and solve complex tasks.

## Why RLM for Horror Stories?

Horror stories require:
- **Consistency** - Characters and settings must remain coherent
- **Pacing** - Tension must build properly over the narrative
- **Atmosphere** - Mood and dread must be maintained throughout
- **Structure** - Stories need proper arc from hook to twist

RLM's recursive decomposition handles this naturally by letting the LLM break down the story generation into structured phases, maintaining context and consistency that single-shot generation often loses.

## Installation

```bash
# Install RLM first
cd /workspace/projects/rlm
pip install -e .

# Then install story generator dependencies
cd /workspace/projects/shorty-storys-generator
pip install -r requirements.txt  # if any additional deps
```

## Quick Start

### Command Line

```bash
# Generate a supernatural horror story
python cli.py "The previous tenant's mail keeps coming. She died in 1987."

# Specify genre
python cli.py --genre tech_horror "My smart home AI knows things about me I never told it."

# Generate from random example
python cli.py --random

# List available genres
python cli.py --list-genres
```

### Python API

```python
from story_generator import generate_story, ShortyStorysGenerator

# Quick generation
result = generate_story(
    premise="The Ring doorbell shows someone at my door. But they're inside the house.",
    genre="tech_horror"
)
print(result.story)

# With more control
generator = ShortyStorysGenerator(
    model="claude-sonnet-4-20250514",
    output_dir="./my_stories",
    verbose=True
)

result = generator.generate(
    premise="Everyone in town remembers my twin sister. I was an only child.",
    genre="psychological",
    title_hint="The Sister I Never Had"
)

generator.save_story(result)
```

## Available Genres

| Genre | Atmosphere | Example |
|-------|------------|---------|
| `supernatural` | Classic ghost/demon territory | Cold spots, wrongness in familiar spaces |
| `psychological` | Inner horror, unreliable reality | Paranoia, isolation, doubt |
| `cosmic_horror` | Vast, incomprehensible dread | Humanity's insignificance, ancient entities |
| `creature` | Primal fear of being prey | Something hunting, sounds in the dark |
| `tech_horror` | Modern fears, digital entities | AI surveillance, algorithmic horror |
| `folk_horror` | Rural, ritualistic evil | Ancient practices, isolated communities |

## Output Format

Stories are optimized for YouTube narration:
- **First-person narration** - More intimate, relatable
- **800-1500 words** - 5-10 minute read time
- **Natural pacing** - Sentence variety for voice acting
- **Strong structure** - Hook → Setup → Build → Confrontation → Twist

## Example Premises

```
"My smart fridge keeps ordering groceries for two people. I live alone."

"The podcast about true crime starts receiving episodes about crimes that haven't happened yet."

"The stars are going out, one by one, in a very specific pattern."

"The town festival happens every 30 years. I just realized why."

"Something in the walls only moves when I'm almost asleep."
```

## Project Structure

```
shorty-storys-generator/
├── cli.py              # Command-line interface
├── story_generator.py  # Main RLM-powered generator
├── prompts.py          # Horror-optimized prompts
├── stories/            # Generated stories
│   └── logs/           # RLM execution logs
└── README.md
```

## How It Works

1. **Premise Analysis** - RLM examines the core horror concept
2. **Structure Planning** - Decomposes into proper narrative beats
3. **Atmosphere Building** - Generates with genre-specific mood
4. **Consistency Tracking** - Maintains character/setting details
5. **Final Synthesis** - Produces coherent, narration-ready story

The recursive nature of RLM means the model can "step back" and ensure the story maintains its tension and atmosphere throughout, rather than losing coherence as single-shot generation often does.

## Tips for Great Premises

- **Be specific** - "A noise in the attic" < "The noise in the attic matches the rhythm of my breathing"
- **Personal stakes** - Connect the horror to something intimate
- **Modern elements** - Tech horror resonates with current audiences
- **The uncanny** - Familiar things acting slightly wrong is deeply unsettling
- **Ambiguity** - Leave room for the RLM to develop mystery

---

*Built by ATLAS for Matt's @ShortyStorys channel*
*Powered by [Recursive Language Models](https://github.com/alexzhang13/rlm)*
