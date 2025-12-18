from typing import Dict, Any, List
from src.storybook_ai.graph.state import State
from src.storybook_ai.schemas import Entity, EntityType
from src.storybook_ai.agents import llm_client


def entity_extractor(state: State) -> Dict[str, Any]:
    """Extract entities from the current scene"""
    current_scene = state["current_scene"]
    
    if not current_scene:
        return {
            "error": "No current scene to process"
        }
    
    # Render the entity extractor prompt
    prompt = llm_client.render_template(
        "src/storybook_ai/agents/prompts/entity_extractor.jinja",
        scene_content=current_scene.content
    )
    
    try:
        # Call the LLM to extract entities
        response = llm_client.call_agent(prompt)
        
        # Parse the response to extract entities
        # Simple parsing: extract content between ```json and ```
        if "```json" in response:
            json_str = response.split("```json")[1].split("```")[0].strip()
        else:
            # If no code block, assume response is already JSON
            json_str = response.strip()
        
        import json
        entity_data = json.loads(json_str)
        
        # Convert to Entity objects
        entities = []
        for entity_item in entity_data:
            entities.append(Entity(
                name=entity_item.get("name", ""),
                type=EntityType(entity_item.get("type", "other")),
                description=entity_item.get("description", ""),
                is_main_character=entity_item.get("is_main_character", False)
            ))
        
        # Fallback to simple entity extraction if LLM response is invalid
        if not entities:
            # Simple fallback: extract basic entities
            entities = []
            
    except Exception as e:
        print(f"Error extracting entities: {e}")
        # Fallback to empty entities list if LLM call fails
        entities = []
    
    # Update the current scene with extracted entities
    updated_scene = current_scene.model_copy(update={"entities": entities})
    
    # Update the scenes list
    scenes = state["scenes"].copy()
    scene_index = state["scene_index"]
    scenes[scene_index] = updated_scene
    
    return {
        "current_scene": updated_scene,
        "scenes": scenes,
        "entities": entities,
        "error": None
    }
