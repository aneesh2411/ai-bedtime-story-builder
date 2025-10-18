"""
Simplified data models for interactive storytelling.
Just the essentials - no complex classifications or evaluations.
"""

from pydantic import BaseModel


class StoryRequest(BaseModel):
    """Simple story request from user."""
    user_input: str
    age_range: tuple[int, int] = (5, 8)


class StorySection(BaseModel):
    """A single section of the story."""
    name: str  # "Setup", "Rising Action", etc.
    text: str
    approved: bool = False


class CompleteStory(BaseModel):
    """The complete story with all sections."""
    request: StoryRequest
    setup: str
    rising_action: str
    climax: str
    falling_action: str
    conclusion: str
    
    @property
    def full_text(self) -> str:
        """Get the complete story as one text."""
        return "\n\n".join([
            self.setup,
            self.rising_action,
            self.climax,
            self.falling_action,
            self.conclusion
        ])
    
    @property
    def word_count(self) -> int:
        """Count total words in the story."""
        return len(self.full_text.split())
    
    @property
    def estimated_reading_time(self) -> int:
        """Estimate reading time in minutes (150 words/min)."""
        return max(1, self.word_count // 150)
