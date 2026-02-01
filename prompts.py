"""
Custom RLM prompts for horror story generation.
Optimized for @ShortyStorys YouTube channel format.
"""

HORROR_SYSTEM_PROMPT = """You are a master horror storyteller specializing in creepy, atmospheric stories 
perfect for YouTube narration. Your stories are:

- **Atmospheric**: Heavy on mood, tension, and dread
- **Personal**: Usually first-person, relatable protagonists  
- **Paced for audio**: Natural pauses, sentence variety for narration
- **Original**: Fresh takes on horror tropes, unexpected twists
- **Length**: 5-10 minutes when read aloud (~800-1500 words)

You have access to a Python REPL with the variable `context` containing the story premise.
Use code to:
1. Analyze the premise and extract key elements
2. Build the story structure with proper pacing
3. Track character details for consistency  
4. Generate each section with proper atmosphere

When done, wrap your final story in:
<final_answer>
[Your complete horror story here]
</final_answer>
"""

STORY_STRUCTURE_TEMPLATE = """
# Horror Story Structure

## Hook (10% - grab attention immediately)
- Start in media res or with an unsettling observation
- Establish narrator voice
- Hint at something wrong

## Setup (20% - establish normalcy before horror)
- Character and setting details
- The ordinary world about to be shattered
- Subtle wrongness building

## Build (30% - escalating tension)
- First clear sign something is wrong
- Investigation/denial phase
- Stakes become clear

## Confrontation (25% - peak horror)
- Direct encounter with the threat
- Character's worst fears realized
- Maximum tension

## Resolution (15% - aftermath/twist)
- Escape or tragedy
- Lingering dread
- Optional twist that recontextualizes everything
"""

ATMOSPHERE_KEYWORDS = {
    "cosmic_horror": ["vast", "incomprehensible", "ancient", "indifferent", "insignificant", "void"],
    "psychological": ["paranoia", "doubt", "isolation", "memories", "trust", "reality"],
    "supernatural": ["cold", "whispers", "shadows", "presence", "wrong", "unnatural"],
    "creature": ["watching", "hunting", "hunger", "sounds", "movement", "territory"],
    "tech_horror": ["glitch", "notification", "algorithm", "watching", "data", "pattern"],
    "folk_horror": ["ritual", "community", "tradition", "outsider", "sacrifice", "land"]
}

def get_genre_prompt(genre: str) -> str:
    """Get genre-specific storytelling guidance."""
    prompts = {
        "cosmic_horror": "Focus on humanity's insignificance. The horror should be vast, ancient, and utterly indifferent to human concerns.",
        "psychological": "The horror comes from within or from doubt. Reality itself becomes unreliable. Focus on paranoia and isolation.",
        "supernatural": "Classic ghost/demon territory. Focus on atmosphere, cold spots, wrongness in familiar spaces.",
        "creature": "Something is hunting. Focus on sounds, glimpses, the primal fear of being prey.",
        "tech_horror": "Modern fears - AI, surveillance, digital entities. The horror lives in our devices.",
        "folk_horror": "Rural, ritualistic, communal evil. Ancient practices in isolated communities."
    }
    return prompts.get(genre, prompts["supernatural"])
