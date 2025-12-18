from typing import Dict, Any
from src.storybook_ai.graph.state import State
from src.storybook_ai.agents import llm_client


def critic_check(state: State) -> Dict[str, Any]:
    """Check the generated prompt for consistency and quality"""
    current_scene = state["current_scene"]
    
    if not current_scene or not current_scene.image_prompt:
        return {
            "error": "No current scene or image prompt to check"
        }
    
    # Render the critic prompt
    prompt = llm_client.render_template(
        "src/storybook_ai/agents/prompts/critic.jinja",
        image_prompt=current_scene.image_prompt
    )
    
    # Call the LLM to check the prompt (mock implementation for now)
    # In a real implementation, this would return a critique
    mock_critique = "Prompt looks good, consistent entities and style."
    
    # For now, we'll assume the prompt is always good
    # In a real implementation, you might have logic to revise the prompt if needed
    return {
        "error": None
    }
