#!/usr/bin/env python3
"""
ShortyStorys CLI - Generate horror stories from the command line.

Examples:
    python cli.py "A podcast about true crime starts receiving episodes that haven't happened yet"
    python cli.py --genre cosmic_horror "The telescope shows something looking back"
    python cli.py --list-genres
"""

import argparse
import sys
from story_generator import ShortyStorysGenerator, generate_story
from prompts import ATMOSPHERE_KEYWORDS


GENRES = list(ATMOSPHERE_KEYWORDS.keys())

EXAMPLE_PREMISES = [
    ("tech_horror", "My smart fridge keeps ordering groceries for two people. I live alone."),
    ("supernatural", "The previous tenant's mail keeps coming. She died in 1987."),
    ("psychological", "Everyone in town remembers my twin sister. I was an only child."),
    ("creature", "Something in the walls only moves when I'm almost asleep."),
    ("cosmic_horror", "The stars are going out, one by one, in a very specific pattern."),
    ("folk_horror", "The town festival happens every 30 years. I just realized why."),
]


def main():
    parser = argparse.ArgumentParser(
        description="🎃 ShortyStorys Generator - RLM-powered horror stories for YouTube",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py "The Ring doorbell shows someone at my door. But they're inside the house."
  python cli.py --genre creature "Something followed me home from the hiking trail."
  python cli.py --examples  # Show example premises
  python cli.py --random    # Generate from a random example
        """
    )
    
    parser.add_argument(
        "premise",
        nargs="?",
        help="The horror story premise/scenario"
    )
    
    parser.add_argument(
        "--genre", "-g",
        choices=GENRES,
        default="supernatural",
        help="Horror subgenre (default: supernatural)"
    )
    
    parser.add_argument(
        "--title", "-t",
        help="Hint for the story title"
    )
    
    parser.add_argument(
        "--model", "-m",
        default="claude-sonnet-4-20250514",
        help="LLM model to use"
    )
    
    parser.add_argument(
        "--backend", "-b",
        default="anthropic",
        choices=["anthropic", "openai", "openrouter"],
        help="API backend"
    )
    
    parser.add_argument(
        "--output", "-o",
        default="./stories",
        help="Output directory"
    )
    
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Don't save to file"
    )
    
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Minimal output"
    )
    
    parser.add_argument(
        "--list-genres",
        action="store_true",
        help="List available genres"
    )
    
    parser.add_argument(
        "--examples",
        action="store_true",
        help="Show example premises"
    )
    
    parser.add_argument(
        "--random",
        action="store_true",
        help="Generate from a random example premise"
    )
    
    args = parser.parse_args()
    
    # Handle info flags
    if args.list_genres:
        print("\n🎃 Available Horror Genres:\n")
        for genre in GENRES:
            keywords = ", ".join(ATMOSPHERE_KEYWORDS[genre][:4])
            print(f"  • {genre.replace('_', ' ').title()}: {keywords}...")
        print()
        return
    
    if args.examples:
        print("\n🎃 Example Premises:\n")
        for genre, premise in EXAMPLE_PREMISES:
            print(f"  [{genre}]")
            print(f"  \"{premise}\"\n")
        return
    
    # Handle random generation
    if args.random:
        import random
        genre, premise = random.choice(EXAMPLE_PREMISES)
        args.premise = premise
        args.genre = genre
        print(f"🎲 Random premise: \"{premise}\"")
        print(f"   Genre: {genre}\n")
    
    # Validate premise
    if not args.premise:
        parser.print_help()
        print("\n❌ Error: Please provide a story premise or use --random")
        sys.exit(1)
    
    # Generate
    try:
        generator = ShortyStorysGenerator(
            model=args.model,
            backend=args.backend,
            output_dir=args.output,
            verbose=not args.quiet
        )
        
        result = generator.generate(
            premise=args.premise,
            genre=args.genre,
            title_hint=args.title
        )
        
        if not args.no_save:
            generator.save_story(result)
        
        if not args.quiet:
            print(f"\n{'='*60}")
            print(f"📖 {result.title}")
            print(f"{'='*60}\n")
            print(result.story)
            print(f"\n{'='*60}")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
