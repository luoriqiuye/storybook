from typing import Dict, Any, List
from src.storybook_ai.graph.state import State
from src.storybook_ai.schemas import StyleCard
from src.storybook_ai.agents import llm_client


def style_cards(state: State) -> Dict[str, Any]:
    """Generate style cards for the story"""
    story_text = state["story_text"]
    
    # Render the style card prompt
    prompt = llm_client.render_template(
        "src/storybook_ai/agents/prompts/style_card.jinja",
        story_text=story_text
    )
    
    try:
        # Call the LLM to generate style cards
        response = llm_client.call_agent(prompt)
        
        # Parse the response to extract style cards
        # Simple parsing: extract content between ```json and ```
        if "```json" in response:
            json_str = response.split("```json")[1].split("```")[0].strip()
        else:
            # If no code block, assume response is already JSON
            json_str = response.strip()
        
        import json
        style_data = json.loads(json_str)
        
        # Convert to StyleCard object
        # The prompt asks for a single style card, but we'll support a list if returned
        style_cards_list = []
        if isinstance(style_data, list):
            # If list is returned
            for i, style_item in enumerate(style_data, 1):
                style_cards_list.append(StyleCard(
                    id=style_item.get("id", f"style_{i}"),
                    title=style_item.get("title", f"Style {i}"),
                    description=style_item.get("description", ""),
                    color_palette=style_item.get("color_palette", []),
                    artistic_influences=style_item.get("artistic_influences", [])
                ))
        else:
            # If single object is returned
            style_cards_list.append(StyleCard(
                id=style_data.get("id", "style_1"),
                title=style_data.get("title", "Generated Style"),
                description=style_data.get("description", ""),
                color_palette=style_data.get("color_palette", []),
                artistic_influences=style_data.get("artistic_influences", [])
            ))
        
        # Fallback if LLM response is invalid
        if not style_cards_list:
            # Simple fallback: use a default style card
            style_cards_list = [
                StyleCard(
                    id="style_1",
                    title="Default Style",
                    description="A clean, modern illustration style",
                    color_palette=["#4A90E2", "#50E3C2", "#F5A623", "#D0021B"],
                    artistic_influences=["Pixar", "Studio Ghibli"]
                )
            ]
            
    except Exception as e:
        print(f"Error generating style cards: {e}")
        # Fallback to default style card if LLM call fails
        style_cards_list = [
            StyleCard(
                id="style_1",
                title="Default Style",
                description="A clean, modern illustration style",
                color_palette=["#4A90E2", "#50E3C2", "#F5A623", "#D0021B"],
                artistic_influences=["Pixar", "Studio Ghibli"]
            )
        ]
    
    return {
        "style_cards": style_cards_list,
        "selected_style_card": style_cards_list[0],
        "error": None
    }
