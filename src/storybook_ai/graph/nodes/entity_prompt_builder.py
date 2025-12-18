from typing import Dict, Any
from src.storybook_ai.graph.state import State


def entity_prompt_builder(state: State) -> Dict[str, Any]:
    """Build image generation prompts for each entity in the current scene"""
    current_scene = state["current_scene"]
    selected_style_card = state["selected_style_card"]
    
    if not current_scene:
        return {
            "error": "No current scene to process"
        }
    
    if not selected_style_card:
        return {
            "error": "No style card selected"
        }
    
    # Initialize dictionaries to store entity prompts
    entity_image_prompts = state.get("entity_image_prompts", {})
    
    # Build prompts for each entity in the scene
    for normalized_entity in current_scene.normalized_entities:
        entity = normalized_entity.entity
        entity_id = entity.registry_id
        
        # Skip if prompt already exists
        if entity_id in entity_image_prompts:
            continue
        
        # Build entity-specific prompt
        entity_prompt = f"""Create a detailed illustration of the following entity:
        
Entity Name: {entity.name}
Entity Type: {entity.type}
Entity Description: {entity.description}
        
Style Requirements:
{selected_style_card.description}
        
Color Palette: {', '.join(selected_style_card.color_palette)}
Artistic Influences: {', '.join(selected_style_card.artistic_influences)}
        
Instructions:
- Focus solely on the entity itself, without any background
- Ensure the entity is clearly visible and detailed
- Follow the style requirements closely
- Create a consistent representation that can be reused across scenes
- Use high-quality, detailed rendering
"""
        
        # Store the prompt
        entity_image_prompts[entity_id] = entity_prompt
    
    return {
        "entity_image_prompts": entity_image_prompts,
        "error": None
    }
