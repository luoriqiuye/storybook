from typing import Dict, Any, List
from src.storybook_ai.graph.state import State
from src.storybook_ai.schemas import NormalizedEntity
from src.storybook_ai.storage import RegistryStore
from src.storybook_ai.config.settings import settings


def normalize_entities(state: State) -> Dict[str, Any]:
    """Normalize entities across scenes for consistent representation"""
    current_scene = state["current_scene"]
    
    if not current_scene:
        return {
            "error": "No current scene to process"
        }
    
    # Initialize registry store
    registry_store = RegistryStore(settings.registry_file)
    
    # Normalize entities (mock implementation for now)
    normalized_entities: List[NormalizedEntity] = []
    
    for entity in current_scene.entities:
        # Generate registry ID for entity
        registry_id = registry_store.generate_entity_id(entity)
        
        # Update entity with registry ID
        updated_entity = entity.model_copy(update={"registry_id": registry_id})
        
        # Create normalized entity
        normalized_entity = NormalizedEntity(
            entity=updated_entity,
            normalized_name=entity.name,
            reference_count=1
        )
        
        normalized_entities.append(normalized_entity)
    
    # Update the current scene with normalized entities
    updated_scene = current_scene.model_copy(update={"normalized_entities": normalized_entities})
    
    # Update the scenes list
    scenes = state["scenes"].copy()
    scene_index = state["scene_index"]
    scenes[scene_index] = updated_scene
    
    return {
        "current_scene": updated_scene,
        "scenes": scenes,
        "normalized_entities": normalized_entities,
        "error": None
    }
