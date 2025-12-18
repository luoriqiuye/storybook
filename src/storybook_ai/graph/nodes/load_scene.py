from typing import Dict, Any
from src.storybook_ai.graph.state import State


def load_scene(state: State) -> Dict[str, Any]:
    """Load the current scene based on the scene index"""
    scenes = state["scenes"]
    scene_index = state["scene_index"]
    
    if scene_index < len(scenes):
        current_scene = scenes[scene_index]
        return {
            "current_scene": current_scene,
            "error": None
        }
    else:
        return {
            "is_finished": True,
            "error": "No more scenes to process"
        }
