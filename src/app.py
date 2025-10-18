"""
Streamlit app for interactive bedtime storytelling.
Simple, clean, user-friendly interface.
"""

import streamlit as st
import uuid
import sys
import os

# Add parent directory to path so we can import from src
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.story_graph import get_story_graph
from src.story_builder import StoryBuilder
from src.models import StoryRequest, CompleteStory
from src.content_filter import get_content_filter


# Page config
st.set_page_config(
    page_title="🌙 Interactive Bedtime Stories",
    page_icon="🌙",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .story-section {
        font-family: 'Georgia', serif;
        font-size: 1.1rem;
        line-height: 1.8;
        padding: 1.5rem;
        background-color: #f8f9fa;
        border-radius: 10px;
        border-left: 4px solid #4A90E2;
        margin: 1rem 0;
        color: #2c3e50;
    }
    .section-header {
        color: #4A90E2;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .progress-indicator {
        padding: 1rem;
        background: linear-gradient(120deg, #a1c4fd 0%, #c2e9fb 100%);
        border-radius: 8px;
        margin: 1rem 0;
        text-align: center;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


def main():
    st.title("🌙 Interactive Bedtime Story Builder")
    st.markdown("Create a unique bedtime story together, one section at a time!")
    
    # Initialize session state
    if 'thread_id' not in st.session_state:
        st.session_state['thread_id'] = str(uuid.uuid4())
    if 'stage' not in st.session_state:
        st.session_state['stage'] = 'input'  # input, building, complete
    if 'result' not in st.session_state:
        st.session_state['result'] = None
    
    # Stage 1: Get User Input
    if st.session_state['stage'] == 'input':
        show_input_stage()
    
    # Stage 2: Building Story
    elif st.session_state['stage'] == 'building':
        show_building_stage()
    
    # Stage 3: Story Complete
    elif st.session_state['stage'] == 'complete':
        show_complete_stage()


def show_input_stage():
    """Show the initial input form."""
    st.markdown("### 📝 Tell Me About Your Story")
    
    # Safety indicator
    st.info("🔒 **Content Safety Active**: All stories are automatically screened for age-appropriate, child-safe content.")
    
    user_input = st.text_area(
        "What story would you like to hear?",
        height=120,
        placeholder="Example: A funny story about a mouse who loves cheese\nExample: An adventure with a brave dragon\nExample: Two friends who discover a magical garden",
        help="Describe the story you'd like. The AI will create characters, setting, and plot!"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        age_min = st.slider("Minimum Age", 5, 10, 5)
    with col2:
        age_max = st.slider("Maximum Age", 5, 10, 8)
    
    st.markdown("---")
    
    if st.button("🚀 Start Building Story", type="primary", use_container_width=True):
        if user_input.strip():
            # Screen user input for safety
            content_filter = get_content_filter()
            is_safe, safety_message = content_filter.screen_user_input(user_input, (age_min, age_max))
            
            if not is_safe:
                st.error(safety_message)
                st.info("💡 **Tip**: For bedtime stories, try requesting adventures, friendships, learning experiences, or magical discoveries!")
            else:
                with st.spinner("🎨 Creating your story setup..."):
                    try:
                        # Initialize graph and run first section
                        graph = get_story_graph()
                        config = {"configurable": {"thread_id": st.session_state['thread_id']}}
                        
                        initial_state = {
                            "user_request": user_input,
                            "age_range": (age_min, age_max),
                            "setup": None,
                            "rising_action": None,
                            "climax": None,
                            "falling_action": None,
                            "conclusion": None,
                            "current_section": "start",
                            "logs": [],
                            "judge_evaluation": None,
                            "improved_story_available": False
                        }
                        
                        # Run until first interrupt (after setup)
                        result = graph.invoke(initial_state, config)
                        
                        st.session_state['result'] = result
                        st.session_state['config'] = config
                        st.session_state['graph'] = graph
                        st.session_state['stage'] = 'building'
                        st.rerun()
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
        else:
            st.warning("⚠️ Please describe the story you'd like!")


def show_building_stage():
    """Show the story building interface with sections."""
    result = st.session_state['result']
    
    # Check if judge evaluation is complete
    if result.get("judge_evaluation") and result.get("conclusion"):
        # Story is complete and judged, move to complete stage
        st.session_state['stage'] = 'complete'
        st.rerun()
        return
    
    # Determine current section
    sections = {
        "setup": ("Setup", "📖", "Characters and setting introduced"),
        "rising_action": ("Rising Action", "⬆️", "Problem emerges"),
        "climax": ("Climax", "⚡", "Facing the challenge"),
        "falling_action": ("Falling Action", "⬇️", "Resolution begins"),
        "conclusion": ("Conclusion", "✨", "Peaceful ending")
    }
    
    # Progress bar
    section_order = ["setup", "rising_action", "climax", "falling_action", "conclusion"]
    current_section = result.get("current_section", "setup")
    
    if current_section in section_order:
        current_idx = section_order.index(current_section)
        progress = (current_idx + 1) / len(section_order)
        st.progress(progress)
        st.caption(f"Step {current_idx + 1} of {len(section_order)}: {sections.get(current_section, ('', '', ''))[0]}")
    
    st.markdown("---")
    
    # Display all completed sections
    for section_key in section_order:
        section_text = result.get(section_key)
        if section_text:
            name, emoji, desc = sections[section_key]
            
            st.markdown(f"### {emoji} {name}")
            st.caption(desc)
            st.markdown(f'<div class="story-section">{section_text}</div>', unsafe_allow_html=True)
            
            # If this is the current section (most recent), show action buttons
            if section_key == current_section:
                st.markdown("---")
                st.markdown("#### 💭 What would you like to do?")
                
                col1, col2, col3 = st.columns([2, 2, 1])
                
                with col1:
                    if st.button(f"✅ Continue to {get_next_section_name(section_key)}", 
                                type="primary", 
                                use_container_width=True,
                                key=f"approve_{section_key}"):
                        continue_story()
                
                with col2:
                    if st.button("🔄 Regenerate This Section", 
                                use_container_width=True,
                                key=f"regen_{section_key}"):
                        regenerate_section(section_key, section_text)
                
                with col3:
                    if st.button("🏠 Start Over", 
                                use_container_width=True,
                                key=f"restart_{section_key}"):
                        restart_story()
                
                # Optional: Request specific changes
                with st.expander("✏️ Request Specific Changes"):
                    feedback = st.text_area(
                        "What would you like to change?",
                        placeholder="Example: Make it funnier\nExample: Add more description\nExample: Change the character's personality",
                        key=f"feedback_{section_key}",
                        height=100
                    )
                    
                    if st.button("Apply Changes", key=f"apply_{section_key}"):
                        if feedback.strip():
                            apply_changes(section_key, section_text, feedback)
                        else:
                            st.warning("Please describe what you'd like to change!")


def show_complete_stage():
    """Show the complete story with judge evaluation."""
    result = st.session_state['result']
    
    st.balloons()
    st.success("🎉 Your Bedtime Story is Complete!")
    
    # Create tabs for different views
    tab1, tab2, tab3 = st.tabs(["📖 Story", "⚖️ Judge Evaluation", "🏗️ System Diagram"])
    
    with tab1:
        # Create complete story
        try:
            complete_story = CompleteStory(
                request=StoryRequest(
                    user_input=result["user_request"],
                    age_range=result["age_range"]
                ),
                setup=result["setup"],
                rising_action=result["rising_action"],
                climax=result["climax"],
                falling_action=result["falling_action"],
                conclusion=result["conclusion"]
            )
            
            # Story stats
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📊 Word Count", complete_story.word_count)
            with col2:
                st.metric("⏱️ Reading Time", f"~{complete_story.estimated_reading_time} min")
            with col3:
                # Show judge score if available
                if result.get("judge_evaluation"):
                    judge_eval = result["judge_evaluation"]
                    st.metric("⚖️ Judge Score", f"{judge_eval.get('total_score', 0)}/100")
            
            st.markdown("---")
            
            # Complete story text
            st.markdown("### 📖 Your Complete Bedtime Story")
            st.markdown(f'<div class="story-section">{complete_story.full_text}</div>', unsafe_allow_html=True)
            
            # Download button
            st.markdown("---")
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                st.download_button(
                    label="📥 Download Story",
                    data=complete_story.full_text,
                    file_name="bedtime_story.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            
            # Start over button
            st.markdown("---")
            if st.button("🔄 Create Another Story", key="restart_story_tab1", type="primary", use_container_width=True):
                restart_story()
            
        except Exception as e:
            st.error(f"Error displaying story: {e}")
            if st.button("🔄 Start Over"):
                restart_story()
    
    with tab2:
        # Judge Evaluation
        st.markdown("### ⚖️ AI Judge Evaluation")
        
        judge_eval = result.get("judge_evaluation")
        if judge_eval:
            # Show total score prominently
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                score = judge_eval.get('total_score', 0)
                score_color = "🟢" if score >= 80 else "🟡" if score >= 60 else "🔴"
                st.markdown(f"## {score_color} Total Score: **{score}/100**")
                if score >= 80:
                    st.success("✅ Story approved for bedtime!")
                else:
                    st.warning("⚠️ Story could use improvement")
            
            st.markdown("---")
            
            # Individual scores
            st.markdown("#### 📊 Detailed Scores (each out of 10)")
            scores = judge_eval.get('scores', {})
            
            # Create two columns for scores
            col1, col2 = st.columns(2)
            with col1:
                st.metric("🎨 Creativity", f"{scores.get('creativity', 0)}/10")
                st.metric("💎 Moral Value", f"{scores.get('moral_value', 0)}/10")
                st.metric("📝 Language Simplicity", f"{scores.get('language_simplicity', 0)}/10")
                st.metric("❤️ Emotional Tone", f"{scores.get('emotional_tone', 0)}/10")
            
            with col2:
                st.metric("🎭 Engagement", f"{scores.get('engagement', 0)}/10")
                st.metric("🛡️ Safety", f"{scores.get('safety', 0)}/10")
                st.metric("🔗 Coherence & Flow", f"{scores.get('coherence', 0)}/10")
            
            # Comments
            st.markdown("---")
            st.markdown("#### 💬 Judge's Comments")
            comments = judge_eval.get('comments', 'No comments provided.')
            st.info(comments)
            
            # Improved story if available
            if judge_eval.get('rewritten_story'):
                st.markdown("---")
                st.markdown("#### 📝 Judge's Improved Version")
                st.markdown(f'<div class="story-section">{judge_eval["rewritten_story"]}</div>', unsafe_allow_html=True)
                
                st.download_button(
                    label="📥 Download Improved Story",
                    data=judge_eval["rewritten_story"],
                    file_name="improved_bedtime_story.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            
            # Full evaluation
            with st.expander("📄 View Full Judge Evaluation"):
                st.text(judge_eval.get('full_evaluation', ''))
        else:
            st.info("⏳ Judge evaluation is being processed...")
    
    with tab3:
        # System Architecture Diagram
        st.markdown("### 🏗️ LangGraph System Architecture")
        st.markdown("This diagram shows the interactive storytelling workflow:")
        
        from src.story_graph import get_graph_mermaid_code, get_graph_diagram
        
        # Try to show PNG diagram first
        try:
            diagram_png = get_graph_diagram()
            if diagram_png:
                st.image(diagram_png, caption="Interactive Story Generation Workflow", width=600)
            else:
                raise Exception("PNG not available")
        except:
            # Fallback to mermaid code
            mermaid_code = get_graph_mermaid_code()
            st.markdown(mermaid_code, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("""
        **Workflow Explanation:**
        1. **Setup**: Introduces characters and setting
        2. **Rising Action**: Problem or challenge emerges
        3. **Climax**: Characters face the main challenge
        4. **Falling Action**: Resolution begins
        5. **Conclusion**: Peaceful ending with moral lesson
        6. **Judge**: AI evaluates the complete story
        
        At each step, the system pauses for your review and feedback!
        """)


def get_next_section_name(current_section: str) -> str:
    """Get the name of the next section."""
    sections = {
        "setup": "Rising Action",
        "rising_action": "Climax",
        "climax": "Falling Action",
        "falling_action": "Conclusion",
        "conclusion": "Complete!"
    }
    return sections.get(current_section, "Next Section")


def continue_story():
    """Continue to the next section of the story."""
    with st.spinner("✨ Generating next section..."):
        try:
            graph = st.session_state['graph']
            config = st.session_state['config']
            
            # Continue from checkpoint
            result = graph.invoke(None, config)
            st.session_state['result'] = result
            
            # Check if story is complete (judge has run)
            if result.get("conclusion") and result.get("judge_evaluation"):
                st.session_state['stage'] = 'complete'
            
            st.rerun()
            
        except Exception as e:
            st.error(f"Error continuing story: {e}")


def regenerate_section(section_key: str, current_text: str):
    """Regenerate the current section."""
    with st.spinner(f"🔄 Regenerating {section_key}..."):
        try:
            result = st.session_state['result']
            builder = StoryBuilder()
            
            # Get context (previous sections)
            context = ""
            sections_order = ["setup", "rising_action", "climax", "falling_action"]
            for s in sections_order:
                if s == section_key:
                    break
                if result.get(s):
                    context += result[s] + "\n\n"
            
            # Regenerate based on section
            if section_key == "setup":
                new_text = builder.generate_setup(result["user_request"], result["age_range"])
            elif section_key == "rising_action":
                new_text = builder.generate_rising_action(result["user_request"], result["setup"])
            elif section_key == "climax":
                new_text = builder.generate_climax(result["user_request"], result["setup"], result["rising_action"])
            elif section_key == "falling_action":
                new_text = builder.generate_falling_action(
                    result["user_request"], result["setup"], result["rising_action"], result["climax"]
                )
            else:  # conclusion
                new_text = builder.generate_conclusion(
                    result["user_request"], result["setup"], result["rising_action"], 
                    result["climax"], result["falling_action"]
                )
            
            # Update result
            result[section_key] = new_text
            st.session_state['result'] = result
            st.success("✅ Section regenerated!")
            st.rerun()
            
        except Exception as e:
            st.error(f"Error regenerating: {e}")


def apply_changes(section_key: str, current_text: str, feedback: str):
    """Apply user feedback to regenerate section."""
    with st.spinner("✏️ Applying your changes..."):
        try:
            result = st.session_state['result']
            builder = StoryBuilder()
            
            # Get context
            context = ""
            sections_order = ["setup", "rising_action", "climax", "falling_action"]
            for s in sections_order:
                if s == section_key:
                    break
                if result.get(s):
                    context += result[s] + "\n\n"
            
            # Regenerate with feedback
            new_text = builder.regenerate_section(
                section_name=section_key.replace("_", " ").title(),
                current_text=current_text,
                user_feedback=feedback,
                context=context.strip()
            )
            
            # Update result
            result[section_key] = new_text
            st.session_state['result'] = result
            st.success("✅ Changes applied!")
            st.rerun()
            
        except Exception as e:
            st.error(f"Error applying changes: {e}")


def restart_story():
    """Reset and start over."""
    st.session_state['stage'] = 'input'
    st.session_state['thread_id'] = str(uuid.uuid4())
    st.session_state['result'] = None
    st.rerun()


if __name__ == "__main__":
    main()

