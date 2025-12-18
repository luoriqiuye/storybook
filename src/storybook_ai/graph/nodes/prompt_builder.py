from typing import Dict, Any
from src.storybook_ai.graph.state import State


def prompt_builder(state: State) -> Dict[str, Any]:
    """Build the image generation prompt for the current scene"""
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
    
    # Build the image prompt (mock implementation for now)
    entities_description = ", ".join([entity.entity.description for entity in current_scene.normalized_entities])
    
    image_prompt = f"{current_scene.content}"\
                   f"\n\nEntities: {entities_description}"\
                   f"\n\nStyle: {selected_style_card.description}"\
                   f"\nColor palette: {', '.join(selected_style_card.color_palette)}"\
                   f"\nArtistic influences: {', '.join(selected_style_card.artistic_influences)}"
    
    # Update the current scene with the generated prompt
    updated_scene = current_scene.model_copy(update={"image_prompt": image_prompt})
    
    # Update the scenes list
    scenes = state["scenes"].copy()
    scene_index = state["scene_index"]
    scenes[scene_index] = updated_scene
    
    return {
        "current_scene": updated_scene,
        "scenes": scenes,
        "generated_prompts": state.get("generated_prompts", []) + [image_prompt],
        "error": None
    }
