# Default values for configuration
DEFAULT_MODEL_NAME = "deepseek-chat"
DEFAULT_LOG_LEVEL = "INFO"

# File paths
DEFAULT_OUTPUT_DIR = "data/outputs"
DEFAULT_REGISTRY_DIR = "data/outputs/registries"
DEFAULT_PROMPTS_DIR = "data/outputs/prompts"
DEFAULT_STORIES_DIR = "data/stories"

# Entity types
ENTITY_TYPES = {
    "CHARACTER": "character",
    "OBJECT": "object",
    "LOCATION": "location",
    "ANIMAL": "animal",
    "OTHER": "other"
}

# Scene splitting constants
DEFAULT_SCENE_MAX_LENGTH = 500
DEFAULT_SCENE_MIN_LENGTH = 200

# LLM constants
DEFAULT_TEMPERATURE = 0.7
DEFAULT_MAX_TOKENS = 2000
