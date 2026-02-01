"""
ShortyStorys Generator - RLM-powered horror story generator for YouTube.

Uses Recursive Language Models to decompose and generate coherent,
atmospheric horror stories optimized for narration.
"""

import os
import json
from datetime import datetime
from pathlib import Path
from typing import Optional
from dataclasses import dataclass

# RLM imports
try:
    from rlm import RLM
    from rlm.logger import RLMLogger
    RLM_AVAILABLE = True
except ImportError:
    RLM_AVAILABLE = False
    print("Warning: RLM not installed. Run: pip install -e /workspace/projects/rlm")

from prompts import HORROR_SYSTEM_PROMPT, get_genre_prompt, STORY_STRUCTURE_TEMPLATE


@dataclass
class StoryResult:
    """Container for generated story and metadata."""
    title: str
    story: str
    genre: str
    premise: str
    word_count: int
    estimated_read_time: float  # minutes
    generated_at: str
    rlm_execution_time: float
    
    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "story": self.story,
            "genre": self.genre,
            "premise": self.premise,
            "word_count": self.word_count,
            "estimated_read_time": self.estimated_read_time,
            "generated_at": self.generated_at,
            "rlm_execution_time": self.rlm_execution_time
        }


class ShortyStorysGenerator:
    """
    RLM-powered horror story generator for YouTube narration.
    
    Uses recursive decomposition to build coherent, atmospheric stories
    with proper pacing for audio content.
    """
    
    def __init__(
        self,
        model: str = "claude-sonnet-4-20250514",
        backend: str = "anthropic",
        output_dir: str = "./stories",
        verbose: bool = True,
        log_rlm: bool = True
    ):
        """
        Initialize the story generator.
        
        Args:
            model: LLM model to use
            backend: API backend (anthropic, openai, openrouter)
            output_dir: Directory to save generated stories
            verbose: Print progress to console
            log_rlm: Save RLM execution logs
        """
        self.model = model
        self.backend = backend
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.verbose = verbose
        self.log_rlm = log_rlm
        
        if log_rlm:
            self.log_dir = self.output_dir / "logs"
            self.log_dir.mkdir(exist_ok=True)
    
    def _build_context(self, premise: str, genre: str, title_hint: Optional[str] = None) -> str:
        """Build the context payload for RLM."""
        genre_guidance = get_genre_prompt(genre)
        
        context = f"""# Horror Story Request

## Premise
{premise}

## Genre
{genre.replace('_', ' ').title()}

## Genre-Specific Guidance
{genre_guidance}

## Story Structure Reference
{STORY_STRUCTURE_TEMPLATE}

## Title Hint
{title_hint if title_hint else "Generate a compelling, mysterious title"}

## Output Requirements
- First-person narration
- 800-1500 words (5-10 min read time)
- Atmospheric, tension-building pacing
- Natural for YouTube narration
- End with lingering dread or twist
"""
        return context
    
    def generate(
        self,
        premise: str,
        genre: str = "supernatural",
        title_hint: Optional[str] = None,
        max_depth: int = 1,
        max_iterations: int = 15
    ) -> StoryResult:
        """
        Generate a horror story from a premise.
        
        Args:
            premise: The core idea/scenario for the story
            genre: Horror subgenre (supernatural, psychological, cosmic_horror, creature, tech_horror, folk_horror)
            title_hint: Optional hint for the story title
            max_depth: RLM recursion depth
            max_iterations: Maximum RLM iterations
            
        Returns:
            StoryResult with the generated story and metadata
        """
        if not RLM_AVAILABLE:
            raise RuntimeError("RLM not available. Install with: pip install -e /workspace/projects/rlm")
        
        context = self._build_context(premise, genre, title_hint)
        
        # Setup RLM
        logger = None
        if self.log_rlm:
            logger = RLMLogger(log_dir=str(self.log_dir))
        
        # Determine API key based on backend
        api_key = None
        if self.backend == "anthropic":
            api_key = os.getenv("ANTHROPIC_API_KEY")
        elif self.backend == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
        elif self.backend == "openrouter":
            api_key = os.getenv("OPENROUTER_API_KEY")
        
        backend_kwargs = {
            "model_name": self.model,
        }
        if api_key:
            backend_kwargs["api_key"] = api_key
        
        rlm = RLM(
            backend=self.backend,
            backend_kwargs=backend_kwargs,
            environment="local",  # Use local REPL for safety
            max_depth=max_depth,
            max_iterations=max_iterations,
            custom_system_prompt=HORROR_SYSTEM_PROMPT,
            logger=logger,
            verbose=self.verbose
        )
        
        if self.verbose:
            print(f"\n🎃 Generating horror story...")
            print(f"   Genre: {genre}")
            print(f"   Premise: {premise[:50]}...")
            print(f"   Model: {self.model}\n")
        
        # Generate with RLM
        result = rlm.completion(context)
        
        # Parse the story
        story_text = result.response
        
        # Extract title (first line or generate one)
        lines = story_text.strip().split('\n')
        if lines[0].startswith('#'):
            title = lines[0].lstrip('#').strip()
            story_text = '\n'.join(lines[1:]).strip()
        else:
            title = title_hint or "Untitled Horror"
        
        # Calculate metrics
        word_count = len(story_text.split())
        read_time = word_count / 150  # ~150 wpm for narration
        
        story_result = StoryResult(
            title=title,
            story=story_text,
            genre=genre,
            premise=premise,
            word_count=word_count,
            estimated_read_time=round(read_time, 1),
            generated_at=datetime.now().isoformat(),
            rlm_execution_time=result.execution_time
        )
        
        if self.verbose:
            print(f"\n✅ Story generated!")
            print(f"   Title: {title}")
            print(f"   Words: {word_count}")
            print(f"   Est. read time: {read_time:.1f} minutes")
            print(f"   RLM time: {result.execution_time:.1f}s")
        
        return story_result
    
    def save_story(self, result: StoryResult, format: str = "md") -> Path:
        """
        Save a generated story to file.
        
        Args:
            result: The StoryResult to save
            format: Output format ('md' or 'json')
            
        Returns:
            Path to the saved file
        """
        # Create safe filename
        safe_title = "".join(c for c in result.title if c.isalnum() or c in " -_").strip()
        safe_title = safe_title.replace(" ", "_")[:50]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if format == "md":
            filename = f"{timestamp}_{safe_title}.md"
            filepath = self.output_dir / filename
            
            content = f"""# {result.title}

*Genre: {result.genre.replace('_', ' ').title()} | Words: {result.word_count} | Read time: {result.estimated_read_time} min*

---

{result.story}

---

*Generated by ShortyStorys Generator | {result.generated_at}*
*Premise: {result.premise}*
"""
            filepath.write_text(content)
            
        else:  # json
            filename = f"{timestamp}_{safe_title}.json"
            filepath = self.output_dir / filename
            filepath.write_text(json.dumps(result.to_dict(), indent=2))
        
        if self.verbose:
            print(f"💾 Saved to: {filepath}")
        
        return filepath


def generate_story(
    premise: str,
    genre: str = "supernatural",
    title: Optional[str] = None,
    save: bool = True
) -> StoryResult:
    """
    Quick function to generate a horror story.
    
    Args:
        premise: The story idea/scenario
        genre: Horror subgenre
        title: Optional title hint
        save: Whether to save to file
        
    Returns:
        StoryResult with the generated story
    """
    generator = ShortyStorysGenerator()
    result = generator.generate(premise, genre, title)
    
    if save:
        generator.save_story(result)
    
    return result


# Example usage
if __name__ == "__main__":
    # Example: Generate a tech horror story
    result = generate_story(
        premise="A smart home AI starts showing me security camera footage from inside my house - but I don't have any cameras.",
        genre="tech_horror",
        title="The Helpful Assistant"
    )
    print(f"\n{'='*60}\n")
    print(result.story)
