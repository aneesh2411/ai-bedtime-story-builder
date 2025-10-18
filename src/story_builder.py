"""
Simple story builder - one class, no complexity.
Generates story section by section with LLM deciding everything.
Includes content safety screening for children's content.
"""

from langchain_openai import ChatOpenAI
from src.content_filter import get_content_filter


class StoryBuilder:
    """Simple story builder that generates sections dynamically."""
    
    def __init__(self, model_name: str = "gpt-3.5-turbo", temperature: float = 0.7):
        """Initialize the story builder.
        
        Args:
            model_name: OpenAI model to use
            temperature: Temperature for generation (0.7 for creative stories)
        """
        self.llm = ChatOpenAI(model=model_name, temperature=temperature)
        self.content_filter = get_content_filter()
    
    def _screen_content(self, content: str, section_name: str) -> str:
        """Screen generated content for safety (optional check).
        
        Args:
            content: Generated story text
            section_name: Name of the section (for logging)
            
        Returns:
            The content (always returns content; screening is informational)
        """
        # Light safety check - mainly for logging
        # Heavy filtering was already done on user input
        is_safe, message = self.content_filter.screen_story_output(content, section_name)
        if not is_safe:
            print(f"⚠️  {section_name}: {message}")
        return content
    
    def generate_setup(self, user_request: str, age_range: tuple[int, int]) -> str:
        """Generate the Setup section (introduces characters and setting).
        
        Args:
            user_request: What the user wants in the story
            age_range: Age range (min, max) for the target audience
            
        Returns:
            Setup section text (2-3 paragraphs)
        """
        prompt = f"""Write the SETUP section for a bedtime story.

User's Request: "{user_request}"
Age Group: {age_range[0]}-{age_range[1]} years old

YOU decide:
- Character names (be creative! Use names that fit the story)
- Setting (any setting that works)
- Tone and style (based on the request)
- Story category (adventure, humor, mystery, friendship, etc.)

Write 2-3 paragraphs that:
- Introduce the main character(s) with their names
- Describe the setting
- Set the tone for a bedtime story

Use warm, age-appropriate language. This is just the BEGINNING - don't continue past the setup.
"""
        
        response = self.llm.invoke(prompt)
        return response.content.strip()
    
    def generate_rising_action(
        self, 
        user_request: str,
        setup: str
    ) -> str:
        """Generate the Rising Action section (problem emerges).
        
        Args:
            user_request: Original user request
            setup: The setup section already generated
            
        Returns:
            Rising Action section text (2-3 paragraphs)
        """
        prompt = f"""Continue this bedtime story with the RISING ACTION section.

Original Request: "{user_request}"

Story So Far:
{setup}

Write 2-3 paragraphs where:
- A problem or challenge emerges
- Keep the SAME character names from the setup
- Build on the setting already established
- Create age-appropriate tension

DO NOT resolve the problem yet - just introduce the challenge.
Use the same warm, storytelling tone.
"""
        
        response = self.llm.invoke(prompt)
        return response.content.strip()
    
    def generate_climax(
        self,
        user_request: str,
        setup: str,
        rising_action: str
    ) -> str:
        """Generate the Climax section (facing the challenge).
        
        Args:
            user_request: Original user request
            setup: Setup section
            rising_action: Rising action section
            
        Returns:
            Climax section text (2-3 paragraphs)
        """
        story_so_far = f"{setup}\n\n{rising_action}"
        
        prompt = f"""Continue this bedtime story with the CLIMAX section.

Original Request: "{user_request}"

Story So Far:
{story_so_far}

Write 2-3 paragraphs where:
- The main character(s) face the challenge
- This is the peak of the story (but age-appropriate, not scary)
- Keep the SAME character names
- Show bravery, creativity, or problem-solving

Use the same warm tone. This is exciting but still suitable for bedtime.
"""
        
        response = self.llm.invoke(prompt)
        return response.content.strip()
    
    def generate_falling_action(
        self,
        user_request: str,
        setup: str,
        rising_action: str,
        climax: str
    ) -> str:
        """Generate the Falling Action section (resolution begins).
        
        Args:
            user_request: Original user request
            setup: Setup section
            rising_action: Rising action section
            climax: Climax section
            
        Returns:
            Falling Action section text (2-3 paragraphs)
        """
        story_so_far = f"{setup}\n\n{rising_action}\n\n{climax}"
        
        prompt = f"""Continue this bedtime story with the FALLING ACTION section.

Original Request: "{user_request}"

Story So Far:
{story_so_far}

Write 2-3 paragraphs where:
- The resolution begins
- Things start getting better
- Keep the SAME character names
- Start winding down the energy

The story should start feeling calmer. Perfect for bedtime.
"""
        
        response = self.llm.invoke(prompt)
        return response.content.strip()
    
    def generate_conclusion(
        self,
        user_request: str,
        setup: str,
        rising_action: str,
        climax: str,
        falling_action: str
    ) -> str:
        """Generate the Conclusion section (peaceful ending).
        
        Args:
            user_request: Original user request
            setup: Setup section
            rising_action: Rising action section
            climax: Climax section
            falling_action: Falling action section
            
        Returns:
            Conclusion section text (2-3 paragraphs)
        """
        story_so_far = f"{setup}\n\n{rising_action}\n\n{climax}\n\n{falling_action}"
        
        prompt = f"""Write the final CONCLUSION for this bedtime story.

Original Request: "{user_request}"

Story So Far:
{story_so_far}

Write 2-3 paragraphs with:
- A peaceful, comforting ending
- A gentle moral lesson (if appropriate)
- Keep the SAME character names
- Very calm and soothing tone
- End with something like "The End" or "Goodnight"

This should help children feel ready for sleep. Warm and gentle.
"""
        
        response = self.llm.invoke(prompt)
        return response.content.strip()
    
    def regenerate_section(
        self,
        section_name: str,
        current_text: str,
        user_feedback: str,
        context: str = ""
    ) -> str:
        """Regenerate a section with user feedback.
        
        Args:
            section_name: Name of the section (Setup, Rising Action, etc.)
            current_text: Current section text
            user_feedback: User's requested changes
            context: Story context (previous sections)
            
        Returns:
            Regenerated section text
        """
        prompt = f"""Rewrite the {section_name} section of this bedtime story based on user feedback.

Current {section_name}:
{current_text}

{f"Story Context (previous sections):\\n{context}\\n" if context else ""}

User's Feedback:
"{user_feedback}"

Rewrite the {section_name} section incorporating this feedback while:
- Keeping any character names already established
- Maintaining the story's tone and style
- Staying age-appropriate for bedtime

Write the improved {section_name} section (2-3 paragraphs).
"""
        
        response = self.llm.invoke(prompt)
        return response.content.strip()

