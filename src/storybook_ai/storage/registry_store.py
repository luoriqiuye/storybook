import json
import os
from typing import List, Optional, Dict, Any
from src.storybook_ai.schemas import RegistryEntry, Entity


class RegistryStore:
    """Store and retrieve registry entries for consistent entity representation"""
    
    def __init__(self, registry_file: str):
        self.registry_file = registry_file
        self.registry: Dict[str, RegistryEntry] = {}
        self._load_registry()
    
    def _load_registry(self) -> None:
        """Load registry from file if it exists"""
        if os.path.exists(self.registry_file):
            with open(self.registry_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for entry_id, entry_data in data.items():
                    self.registry[entry_id] = RegistryEntry(**entry_data)
    
    def save_registry(self) -> None:
        """Save registry to file"""
        # Ensure directory exists
        os.makedirs(os.path.dirname(self.registry_file), exist_ok=True)
        
        with open(self.registry_file, 'w', encoding='utf-8') as f:
            json.dump(
                {entry_id: entry.model_dump() for entry_id, entry in self.registry.items()},
                f,
                ensure_ascii=False,
                indent=2
            )
    
    def add_entry(self, entry: RegistryEntry) -> None:
        """Add a new entry to the registry"""
        self.registry[entry.entity_id] = entry
        self.save_registry()
    
    def get_entry(self, entity_id: str) -> Optional[RegistryEntry]:
        """Get an entry from the registry by ID"""
        return self.registry.get(entity_id)
    
    def get_entry_by_name(self, name: str) -> Optional[RegistryEntry]:
        """Get an entry from the registry by name"""
        for entry in self.registry.values():
            if entry.name == name:
                return entry
        return None
    
    def update_entry(self, entity_id: str, updates: Dict[str, Any]) -> None:
        """Update an existing entry"""
        if entity_id in self.registry:
            entry = self.registry[entity_id]
            updated_entry = entry.model_copy(update=updates)
            self.registry[entity_id] = updated_entry
            self.save_registry()
    
    def get_all_entries(self) -> List[RegistryEntry]:
        """Get all registry entries"""
        return list(self.registry.values())
    
    def generate_entity_id(self, entity: Entity) -> str:
        """Generate a unique ID for an entity"""
        return f"{entity.type}_{entity.name.lower().replace(' ', '_')}"
