"""
Main entry point for the Interactive Bedtime Story Builder.
Launches the Streamlit web application.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv


def main():
    """Launch the Streamlit app."""
    # Get the directory where this script is located
    project_root = Path(__file__).parent.absolute()
    
    # Change to project root directory
    os.chdir(project_root)
    
    # Load environment variables
    load_dotenv()
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found in environment variables")
        print("Please create a .env file with your OpenAI API key:")
        print("  OPENAI_API_KEY=your-key-here")
        sys.exit(1)
    
    print("🌙 Starting Interactive Bedtime Story Builder...")
    print("🚀 Launching Streamlit app...")
    print(f"📁 Working directory: {project_root}")
    
    # Launch Streamlit from project root
    os.system("streamlit run src/app.py")


if __name__ == "__main__":
    main()
