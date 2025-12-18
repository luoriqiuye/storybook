from typing import TypedDict, List, Optional, Dict
from src.storybook_ai.schemas import Scene, NormalizedEntity, StyleCard, StoryMetadata


class State(TypedDict):
    """State for the LangGraph workflow"""
    # Inputs
    story_text: str
    story_metadata: Optional[StoryMetadata] = None
    
    # Processed data
    scenes: List[Scene] = []
    current_scene: Optional[Scene] = None
    scene_index: int = 0
    
    # Entities
    entities: List[NormalizedEntity] = []
    normalized_entities: List[NormalizedEntity] = []
    
    # Style cards
    style_cards: List[StyleCard] = []
    selected_style_card: Optional[StyleCard] = None
    
    # Outputs
    generated_prompts: List[str] = []
    generated_images: List[str] = []
    generated_entity_images: Dict[str, str] = {}  # entity_id -> image_url
    entity_image_prompts: Dict[str, str] = {}     # entity_id -> prompt
    
    # Control flags
    is_finished: bool = False
    error: Optional[str] = None
