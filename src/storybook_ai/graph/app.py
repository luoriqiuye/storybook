from langgraph.graph import StateGraph, END
from src.storybook_ai.graph.state import State
from src.storybook_ai.graph.nodes import (
    scene_splitter,
    load_scene,
    entity_extractor,
    normalize_entities,
    entity_prompt_builder,
    image_generator,
    style_cards,
    prompt_builder,
    critic_check,
    next_scene,
)


def build_graph():
    """Build the LangGraph workflow"""
    # Create the state graph
    workflow = StateGraph(State)
    
    # Add nodes to the graph
    workflow.add_node("scene_splitter", scene_splitter)
    workflow.add_node("load_scene", load_scene)
    workflow.add_node("entity_extractor", entity_extractor)
    workflow.add_node("normalize_entities", normalize_entities)
    workflow.add_node("entity_prompt_builder", entity_prompt_builder)
    workflow.add_node("image_generator", image_generator)
    workflow.add_node("style_cards", style_cards)
    workflow.add_node("prompt_builder", prompt_builder)
    workflow.add_node("critic_check", critic_check)
    workflow.add_node("next_scene", next_scene)
    
    # Define edges - simplified workflow for entity extraction and image generation
    workflow.set_entry_point("scene_splitter")
    
    workflow.add_edge("scene_splitter", "style_cards")
    workflow.add_edge("style_cards", "load_scene")
    workflow.add_edge("load_scene", "entity_extractor")
    workflow.add_edge("entity_extractor", "normalize_entities")
    workflow.add_edge("normalize_entities", "entity_prompt_builder")
    workflow.add_edge("entity_prompt_builder", "image_generator")
    workflow.add_edge("image_generator", "next_scene")
    
    # Conditional edge for next scene - simplified to stop after all scenes are processed
    def should_continue(state: State):
        if state["is_finished"] or state["scene_index"] >= len(state["scenes"]):
            return END
        return "load_scene"
    
    workflow.add_conditional_edges("next_scene", should_continue)
    
    # Compile the graph
    compiled_graph = workflow.compile()
    
    return compiled_graph
