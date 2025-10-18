"""
Simplified LangGraph workflow for interactive storytelling.
Generates story section-by-section with user approval at each step.
Includes judge evaluation after story completion.
"""

from typing import Dict, TypedDict
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from src.story_builder import StoryBuilder
from src.judge import judge_story_node


# Simple state - just the essentials
class StoryState(TypedDict):
    """State for the interactive story graph."""
    user_request: str
    age_range: tuple
    setup: str | None
    rising_action: str | None
    climax: str | None
    falling_action: str | None
    conclusion: str | None
    current_section: str
    logs: list[str]
    judge_evaluation: dict | None
    improved_story_available: bool


def _get_builder():
    """Get or create story builder instance."""
    return StoryBuilder()


def generate_setup_node(state: Dict) -> Dict:
    """Generate the Setup section."""
    state["logs"] = state.get("logs", []) + [
        "📝 Generating Setup (introducing characters and setting)..."
    ]
    
    builder = _get_builder()
    setup = builder.generate_setup(
        user_request=state["user_request"],
        age_range=state["age_range"]
    )  # Returns string directly
    
    state["setup"] = setup
    state["current_section"] = "setup"
    state["logs"] = state.get("logs", []) + ["✓ Setup complete!"]
    
    return state


def generate_rising_action_node(state: Dict) -> Dict:
    """Generate the Rising Action section."""
    state["logs"] = state.get("logs", []) + [
        "📝 Generating Rising Action (problem emerges)..."
    ]
    
    builder = _get_builder()
    rising_action = builder.generate_rising_action(
        user_request=state["user_request"],
        setup=state["setup"]
    )  # Returns string directly
    
    state["rising_action"] = rising_action
    state["current_section"] = "rising_action"
    state["logs"] = state.get("logs", []) + ["✓ Rising Action complete!"]
    
    return state


def generate_climax_node(state: Dict) -> Dict:
    """Generate the Climax section."""
    state["logs"] = state.get("logs", []) + [
        "📝 Generating Climax (facing the challenge)..."
    ]
    
    builder = _get_builder()
    climax = builder.generate_climax(
        user_request=state["user_request"],
        setup=state["setup"],
        rising_action=state["rising_action"]
    )  # Returns string directly
    
    state["climax"] = climax
    state["current_section"] = "climax"
    state["logs"] = state.get("logs", []) + ["✓ Climax complete!"]
    
    return state


def generate_falling_action_node(state: Dict) -> Dict:
    """Generate the Falling Action section."""
    state["logs"] = state.get("logs", []) + [
        "📝 Generating Falling Action (resolution begins)..."
    ]
    
    builder = _get_builder()
    falling_action = builder.generate_falling_action(
        user_request=state["user_request"],
        setup=state["setup"],
        rising_action=state["rising_action"],
        climax=state["climax"]
    )  # Returns string directly
    
    state["falling_action"] = falling_action
    state["current_section"] = "falling_action"
    state["logs"] = state.get("logs", []) + ["✓ Falling Action complete!"]
    
    return state


def generate_conclusion_node(state: Dict) -> Dict:
    """Generate the Conclusion section."""
    state["logs"] = state.get("logs", []) + [
        "📝 Generating Conclusion (peaceful ending)..."
    ]
    
    builder = _get_builder()
    conclusion = builder.generate_conclusion(
        user_request=state["user_request"],
        setup=state["setup"],
        rising_action=state["rising_action"],
        climax=state["climax"],
        falling_action=state["falling_action"]
    )  # Returns string directly
    
    state["conclusion"] = conclusion
    state["current_section"] = "conclusion"
    state["logs"] = state.get("logs", []) + ["✓ Story complete! 🎉"]
    
    return state


def create_story_graph():
    """Create the interactive storytelling graph with judge evaluation.
    
    Returns:
        Compiled StateGraph with checkpointer and interrupts
    """
    workflow = StateGraph(StoryState)
    
    # Add nodes for each section
    workflow.add_node("setup", generate_setup_node)
    workflow.add_node("rising_action", generate_rising_action_node)
    workflow.add_node("climax", generate_climax_node)
    workflow.add_node("falling_action", generate_falling_action_node)
    workflow.add_node("conclusion", generate_conclusion_node)
    workflow.add_node("judge", judge_story_node)  # NEW: Judge evaluates complete story
    
    # Linear flow through story sections
    workflow.set_entry_point("setup")
    workflow.add_edge("setup", "rising_action")
    workflow.add_edge("rising_action", "climax")
    workflow.add_edge("climax", "falling_action")
    workflow.add_edge("falling_action", "conclusion")
    workflow.add_edge("conclusion", "judge")  # Judge evaluates after story is complete
    workflow.add_edge("judge", END)  # End after judge evaluation
    
    # Compile with checkpointer and interrupts
    # Pauses after each section for user review (judge runs automatically)
    checkpointer = MemorySaver()
    return workflow.compile(
        checkpointer=checkpointer,
        interrupt_after=["setup", "rising_action", "climax", "falling_action"]
    )


# Global graph instance
_graph = None


def get_story_graph():
    """Get or create the story graph singleton."""
    global _graph
    if _graph is None:
        _graph = create_story_graph()
    return _graph


def get_graph_diagram():
    """Get the Mermaid diagram representation of the story graph.
    
    Returns:
        Mermaid diagram as PNG bytes, or None if generation fails
    """
    try:
        graph = get_story_graph()
        # Get the mermaid PNG representation
        return graph.get_graph().draw_mermaid_png()
    except Exception as e:
        print(f"Could not generate diagram: {e}")
        return None


def get_graph_mermaid_code():
    """Get the Mermaid code for the story graph.
    
    Returns:
        Mermaid diagram code as string
    """
    try:
        graph = get_story_graph()
        return graph.get_graph().draw_mermaid()
    except Exception:
        # Fallback: return a simple mermaid diagram
        return """```mermaid
graph TD
    Start([User Request]) --> Setup[Setup Section]
    Setup --> |User Reviews| RA[Rising Action]
    RA --> |User Reviews| Climax[Climax]
    Climax --> |User Reviews| FA[Falling Action]
    FA --> |User Reviews| Conclusion[Conclusion]
    Conclusion --> Judge[Judge Evaluation]
    Judge --> |Score >= 80| End([Complete Story])
    Judge --> |Score < 80| Improved([Improved Story Available])
    
    style Setup fill:#a1c4fd
    style RA fill:#a1c4fd
    style Climax fill:#a1c4fd
    style FA fill:#a1c4fd
    style Conclusion fill:#a1c4fd
    style Judge fill:#ffd89b
    style End fill:#9be7ac
```"""

