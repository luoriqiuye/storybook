#!/usr/bin/env python3
"""Run the sample story through the storybook illustrator pipeline"""

import os
from src.storybook_ai.pipelines import run_book


def main():
    """Main function to run the sample story"""
    # Read the sample story
    story_file = "data/stories/sample_story.txt"
    
    if not os.path.exists(story_file):
        print(f"Error: Story file {story_file} not found")
        return
    
    with open(story_file, 'r', encoding='utf-8') as f:
        story_text = f.read()
    
    print("Running sample story through the pipeline...")
    
    # Run the book pipeline
    result = run_book(
        story_text=story_text,
        output_file="data/outputs/sample_result.json"
    )
    
    print("Pipeline completed successfully!")
    print(f"Results saved to data/outputs/sample_result.json")
    print(f"\nSummary:")
    print(f"- Number of scenes: {len(result.get('scenes', []))}")
    print(f"- Number of prompts generated: {len(result.get('generated_prompts', []))}")
    print(f"- Number of entities extracted: {len(result.get('entities', []))}")


if __name__ == "__main__":
    main()
