from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum


class EntityType(str, Enum):
    """Type of entity extracted from the story"""
    CHARACTER = "character"
    OBJECT = "object"
    LOCATION = "location"
    ANIMAL = "animal"
    OTHER = "other"


class Entity(BaseModel):
    """An entity extracted from the story"""
    name: str = Field(..., description="Name of the entity")
    type: EntityType = Field(..., description="Type of the entity")
    description: str = Field(..., description="Detailed description of the entity")
    is_main_character: bool = Field(False, description="Whether this is a main character")
    registry_id: Optional[str] = Field(None, description="Unique ID for registry tracking")


class NormalizedEntity(BaseModel):
    """A normalized entity with consistent representation"""
    entity: Entity
    normalized_name: str = Field(..., description="Normalized name for consistent reference")
    reference_count: int = Field(0, description="Number of times this entity is referenced")


class Scene(BaseModel):
    """A scene extracted from the story"""
    id: str = Field(..., description="Unique scene ID")
    content: str = Field(..., description="Scene text content")
    entities: List[Entity] = Field(default_factory=list, description="Entities in this scene")
    normalized_entities: List[NormalizedEntity] = Field(default_factory=list, description="Normalized entities")
    style_card_id: Optional[str] = Field(None, description="Associated style card ID")
    image_prompt: Optional[str] = Field(None, description="Generated image prompt")


class StyleCard(BaseModel):
    """A style card defining the illustration style"""
    id: str = Field(..., description="Unique style card ID")
    title: str = Field(..., description="Style card title")
    description: str = Field(..., description="Detailed style description")
    color_palette: List[str] = Field(default_factory=list, description="Color palette for the style")
    artistic_influences: List[str] = Field(default_factory=list, description="Artistic influences")


class StoryMetadata(BaseModel):
    """Metadata about the story"""
    title: Optional[str] = Field(None, description="Story title")
    author: Optional[str] = Field(None, description="Story author")
    genre: Optional[str] = Field(None, description="Story genre")
    word_count: int = Field(0, description="Total word count")
    scene_count: int = Field(0, description="Number of scenes")


class RegistryEntry(BaseModel):
    """An entry in the entity registry"""
    entity_id: str = Field(..., description="Unique entity ID")
    name: str = Field(..., description="Entity name")
    type: EntityType = Field(..., description="Entity type")
    canonical_description: str = Field(..., description="Canonical description for consistent representation")
    visual_attributes: Dict[str, Any] = Field(default_factory=dict, description="Visual attributes for consistent illustration")
    references: List[str] = Field(default_factory=list, description="Scene IDs where this entity appears")
