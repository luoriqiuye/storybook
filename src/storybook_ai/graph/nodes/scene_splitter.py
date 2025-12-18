from typing import Dict, Any, List
from pydantic import BaseModel
from src.storybook_ai.graph.state import State
from src.storybook_ai.schemas import Scene
from src.storybook_ai.agents import llm_client


# Temporary response model for scene splitting
class SceneSplitResponse(BaseModel):
    scenes: List[Dict[str, str]]


def scene_splitter(state: State) -> Dict[str, Any]:
    """Split the story text into scenes"""
    story_text = state["story_text"]
    
    # Render the scene splitter prompt
    prompt = llm_client.render_template(
        "src/storybook_ai/agents/prompts/scene_splitter.jinja",
        story_text=story_text
    )
    
    try:
        # Call the LLM to split scenes
        response = llm_client.call_agent(prompt)
        
        # Parse the response to extract scenes
        # Note: We'll use a simple parsing approach for now
        # In a production system, you'd want to use response_format={"type": "json_object"}
        # and parse with Pydantic for better reliability
        
        # Simple parsing: extract content between ```json and ```
        if "```json" in response:
            json_str = response.split("```json")[1].split("```")[0].strip()
        else:
            # If no code block, assume response is already JSON
            json_str = response.strip()
        
        import json
        scene_data = json.loads(json_str)
        
        # Convert to Scene objects
        scenes = []
        for i, scene_item in enumerate(scene_data, 1):
            scenes.append(Scene(
                id=f"scene_{i}",
                content=scene_item.get("content", ""),
                entities=[],
                normalized_entities=[]
            ))
        
        # Fallback to simple splitting if LLM response is invalid
        if not scenes:
            # Simple fallback: split into 2 scenes
            scenes = [
                Scene(
                    id="scene_1",
                    content=story_text[:500],
                    entities=[],
                    normalized_entities=[]
                ),
                Scene(
                    id="scene_2",
                    content=story_text[500:],
                    entities=[],
                    normalized_entities=[]
                )
            ]
            
    except Exception as e:
        print(f"Error splitting scenes: {e}")
        # Fallback to simple splitting if LLM call fails
        scenes = [
            Scene(
                id="scene_1",
                content=story_text[:500],
                entities=[],
                normalized_entities=[]
            ),
            Scene(
                id="scene_2",
                content=story_text[500:],
                entities=[],
                normalized_entities=[]
            )
        ]
    
    return {
        "scenes": scenes,
        "scene_index": 0,
        "current_scene": scenes[0] if scenes else None
    }
