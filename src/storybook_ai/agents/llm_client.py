from typing import Dict, Any, Optional, TypeVar, Type
from jinja2 import Template
import json
from openai import OpenAI
from src.storybook_ai.config.settings import settings
from src.storybook_ai.config.constants import DEFAULT_TEMPERATURE, DEFAULT_MAX_TOKENS

# For JSON response parsing
T = TypeVar('T')


class LLMClient:
    """LLM client for calling AI models with structured outputs"""
    
    def __init__(self):
        self.api_key = settings.openai_api_key
        self.base_url = settings.openai_base_url
        self.model_name = settings.model_name
        
        # Initialize OpenAI client
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )
    
    def load_template(self, template_path: str) -> Template:
        """Load a Jinja2 template from file"""
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()
        return Template(template_content)
    
    def render_template(self, template_path: str, **kwargs) -> str:
        """Render a Jinja2 template with provided variables"""
        template = self.load_template(template_path)
        return template.render(**kwargs)
    
    def call_agent_json(self, prompt: str, response_model: Type[T]) -> T:
        """Call the LLM and return parsed JSON response"""
        try:
            # Call the OpenAI API with JSON format instruction
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant that responds in valid JSON format."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                response_format={"type": "json_object"},
                temperature=0.7,
                max_tokens=2000
            )
            
            # Extract the response content
            response_content = response.choices[0].message.content
            
            # Parse JSON response
            response_data = json.loads(response_content)
            
            # Validate and return parsed response
            return response_model(**response_data)
        except Exception as e:
            print(f"Error calling LLM for JSON response: {e}")
            # Return a default response in case of error
            return response_model()

    
    def call_agent(self, prompt: str, temperature: float = DEFAULT_TEMPERATURE, 
                   max_tokens: int = DEFAULT_MAX_TOKENS) -> str:
        """Call the LLM and return raw text response"""
        try:
            # Call the OpenAI API
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            # Extract and return the response content
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error calling LLM: {e}")
            # Return a fallback response in case of error
            return ""



# Singleton instance
llm_client = LLMClient()
