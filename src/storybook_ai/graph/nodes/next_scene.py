from typing import Dict, Any
from src.storybook_ai.graph.state import State


def next_scene(state: State) -> Dict[str, Any]:
    """Move to the next scene"""
    current_index = state["scene_index"]
    scenes = state["scenes"]
    
    next_index = current_index + 1
    
    if next_index < len(scenes):
        return {
            "scene_index": next_index,
            "is_finished": False,
            "error": None
        }
    else:
        return {
            "scene_index": next_index,
            "is_finished": True,
            "error": None
        }
