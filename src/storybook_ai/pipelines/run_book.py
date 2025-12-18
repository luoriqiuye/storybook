import json
from typing import Dict, Any
from src.storybook_ai.graph import build_graph
from src.storybook_ai.schemas import StoryMetadata
from src.storybook_ai.config.settings import settings


def run_book(story_text: str, output_file: str = None) -> Dict[str, Any]:
    """Main pipeline to generate storybook illustrations"""
    # Build the workflow graph
    workflow = build_graph()
    
    # Create story metadata
    story_metadata = StoryMetadata(
        word_count=len(story_text.split()),
        title="Generated Story"
    )
    
    # Run the workflow with increased recursion limit for debugging
    result = workflow.invoke(
        {
            "story_text": story_text,
            "story_metadata": story_metadata
        },
        config={"recursion_limit": 50}
    )
    
    # Save the results if output file is provided
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2, default=str)
    
    return result
