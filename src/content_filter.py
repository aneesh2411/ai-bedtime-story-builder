"""
Content filtering and safety using OpenAI Moderation API.
Screens both user input and generated content for inappropriate material.
"""

from openai import OpenAI
from typing import Dict, Tuple
import os


class ContentFilter:
    """Content moderation for children's bedtime stories."""
    
    def __init__(self):
        """Initialize OpenAI client for moderation."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    def moderate_content(self, text: str) -> Dict:
        """Check if content is safe using OpenAI Moderation API.
        
        Args:
            text: Content to moderate (user input or generated story)
            
        Returns:
            Dict with moderation results:
                - flagged: bool (True if content violates policies)
                - safe: bool (True if content is safe)
                - categories: Dict of flagged categories
                - category_scores: Dict of scores per category
                - reason: str (explanation if flagged)
        """
        try:
            response = self.client.moderations.create(input=text)
            result = response.results[0]
            
            # Extract categories that were flagged
            flagged_categories = []
            if result.flagged:
                categories_dict = result.categories.model_dump()
                for category, is_flagged in categories_dict.items():
                    if is_flagged:
                        flagged_categories.append(category.replace('_', ' ').title())
            
            return {
                "flagged": result.flagged,
                "safe": not result.flagged,
                "categories": result.categories.model_dump(),
                "category_scores": result.category_scores.model_dump(),
                "flagged_categories": flagged_categories,
                "reason": self._generate_reason(flagged_categories) if result.flagged else None
            }
        except Exception as e:
            # If moderation API fails, log error but don't block (fail open for better UX)
            print(f"⚠️  Moderation API error: {e}")
            return {
                "flagged": False,
                "safe": True,
                "categories": {},
                "category_scores": {},
                "flagged_categories": [],
                "reason": None,
                "error": str(e)
            }
    
    def _generate_reason(self, flagged_categories: list) -> str:
        """Generate user-friendly explanation for flagged content.
        
        Args:
            flagged_categories: List of category names that were flagged
            
        Returns:
            User-friendly explanation string
        """
        if not flagged_categories:
            return "Content may not be appropriate for children."
        
        categories_str = ", ".join(flagged_categories)
        return f"Content was flagged for: {categories_str}. Please try a different story request."
    
    def screen_user_input(self, user_input: str, age_range: Tuple[int, int]) -> Tuple[bool, str]:
        """Screen user's story request before generation.
        
        Args:
            user_input: User's story request
            age_range: Target age range (e.g., (5, 8))
            
        Returns:
            Tuple of (is_safe: bool, message: str)
        """
        # First check with moderation API
        result = self.moderate_content(user_input)
        
        if not result["safe"]:
            return False, f"❌ {result['reason']}\n\nFor children's bedtime stories, please request wholesome, age-appropriate content."
        
        # Additional checks for children's content
        warning_keywords = [
            'scary', 'frightening', 'terrifying', 'nightmare', 'horror',
            'violent', 'blood', 'death', 'kill', 'murder',
            'sad ending', 'tragedy', 'grief'
        ]
        
        lower_input = user_input.lower()
        found_warnings = [kw for kw in warning_keywords if kw in lower_input]
        
        if found_warnings:
            return False, f"⚠️  For bedtime stories (ages {age_range[0]}-{age_range[1]}), please avoid themes like: {', '.join(found_warnings)}.\n\nTry requesting a gentle, positive story instead!"
        
        return True, "✅ Story request looks great!"
    
    def screen_story_output(self, story_text: str, section_name: str = "story") -> Tuple[bool, str]:
        """Screen generated story content before displaying to user.
        
        Args:
            story_text: Generated story text
            section_name: Name of the story section (for logging)
            
        Returns:
            Tuple of (is_safe: bool, message: str)
        """
        result = self.moderate_content(story_text)
        
        if not result["safe"]:
            # This shouldn't happen often with bedtime story prompts, but just in case
            return False, f"⚠️  The generated {section_name} was flagged by our safety filter. Regenerating with safer content..."
        
        return True, "✅ Content approved"
    
    def get_detailed_report(self, text: str) -> str:
        """Get detailed moderation report for debugging/logging.
        
        Args:
            text: Content to analyze
            
        Returns:
            Formatted report string
        """
        result = self.moderate_content(text)
        
        report = f"""
🔍 Content Moderation Report
{'='*50}
Safe: {'✅ Yes' if result['safe'] else '❌ No'}
Flagged: {'⚠️  Yes' if result['flagged'] else '✅ No'}
"""
        
        if result['flagged']:
            report += f"\nFlagged Categories: {', '.join(result['flagged_categories'])}\n"
            report += f"Reason: {result['reason']}\n"
        
        if result.get('error'):
            report += f"\n⚠️  Error: {result['error']}\n"
        
        return report


# Global filter instance
_filter_instance = None

def get_content_filter() -> ContentFilter:
    """Get or create the global content filter instance."""
    global _filter_instance
    if _filter_instance is None:
        _filter_instance = ContentFilter()
    return _filter_instance

