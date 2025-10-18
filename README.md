# 🌙 Interactive Bedtime Story Builder

An interactive bedtime storytelling system powered by LangGraph and OpenAI, featuring an **AI Judge** for quality assurance.

## ✨ Features

- **Interactive Story Building** - Create stories section by section with your input at each step
- **🔒 Content Safety System** - OpenAI Moderation API screens all input/output for child-safe content
- **AI Judge System** - Automatic evaluation across 7 quality dimensions (creativity, moral value, language, tone, engagement, safety, coherence)
- **Automated Improvement** - Judge rewrites stories scoring below 80/100 to meet bedtime standards
- **LLM-Decided Creativity** - AI chooses character names, settings, and story style
- **User Control** - Approve, regenerate, or modify each section before continuing
- **Age-Appropriate** - Stories tailored for children ages 5-10
- **System Visualization** - View the LangGraph workflow diagram
- **LangGraph State Management** - Proper checkpointing and interrupts for seamless interaction

## 🏗️ Architecture

Clean, user-centric architecture with AI quality assurance:

```
User Request
    ↓
📖 Setup Section (introduces characters & setting)
    ↓
[⏸️ User Reviews & Approves]
    ↓
📖 Rising Action (problem emerges)
    ↓
[⏸️ User Reviews & Approves]
    ↓
📖 Climax (facing the challenge)
    ↓
[⏸️ User Reviews & Approves]
    ↓
📖 Falling Action (resolution begins)
    ↓
[⏸️ User Reviews & Approves]
    ↓
📖 Conclusion (peaceful ending)
    ↓
⚖️ AI Judge Evaluation
    ├─ Score >= 80/100 → ✅ Story Approved!
    └─ Score < 80/100 → 📝 Auto-Improved Version Provided
```

## 📁 Project Structure

```
.
├── main.py                 # Entry point
├── src/
│   ├── story_builder.py    # Story generation agent
│   ├── judge.py            # AI Judge for evaluation
│   ├── content_filter.py   # 🔒 Content safety & moderation
│   ├── story_graph.py      # LangGraph workflow with judge
│   ├── models.py           # Data models
│   └── app.py              # Streamlit UI with 3 tabs
├── requirements.txt
├── CONTENT_SAFETY.md       # Safety system documentation
└── .env                    # OPENAI_API_KEY
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Using uv (recommended)
uv sync

# Or using pip
pip install -r requirements.txt
```

### 2. Set Up API Key

Create a `.env` file:

```
OPENAI_API_KEY=your-openai-api-key-here
```

### 3. Run the App

```bash
# Option 1: Using main.py
python main.py

# Option 2: Direct streamlit
streamlit run src/app.py
```

## 🎯 How to Use

1. **Enter Your Story Request**
   - Example: "A funny story about a mouse who loves cheese"
   - Example: "An adventure with a brave dragon"
   - Example: "Two friends who discover a magical garden"

2. **Review Each Section**
   - The AI generates the Setup section
   - Read it and decide:
     - ✅ Continue to next section
     - 🔄 Regenerate this section
     - ✏️ Request specific changes

3. **Build Your Story**
   - Repeat for Rising Action, Climax, Falling Action, and Conclusion
   - You're in control at every step!

4. **View Judge Evaluation**
   - After the story is complete, it's automatically evaluated by the AI Judge
   - View detailed scores across 7 quality dimensions
   - If the story scores below 80/100, an improved version is automatically generated
   - Compare the original and improved versions

5. **Download & Enjoy**
   - Get your complete bedtime story
   - Download as a text file (or improved version if available)
   - View the system architecture diagram
   - Create another story!

## 🎨 Key Design Principles

### Simplicity
- Clean, linear workflow with 6 nodes (5 story sections + judge)
- No RAG/databases required
- Automated quality assurance via AI Judge
- Pure interactive storytelling with guardrails!

### User Control
- You decide if each section is good enough
- Regenerate as many times as you want
- Request specific changes

### LLM Freedom
- AI decides character names
- AI decides setting and style
- AI creates the story arc
- No rigid categories or templates

## 🔧 Technical Details

**Stack:**
- **LangGraph** - State management and interrupts
- **OpenAI GPT-3.5-turbo** - Story generation
- **Streamlit** - Web interface
- **Pydantic** - Data validation

**How It Works:**
- LangGraph creates a linear workflow with 5 nodes (one per section)
- After each node, execution pauses (interrupt)
- User reviews and approves or regenerates
- Checkpointer maintains state across interrupts
- Each section builds on the previous ones

## 📊 Story Flow

Each story follows the classic 5-act structure:

1. **Setup** - Introduces characters and setting
2. **Rising Action** - Problem or challenge emerges
3. **Climax** - Characters face the main challenge
4. **Falling Action** - Resolution begins, things improve
5. **Conclusion** - Peaceful ending with optional moral lesson

## 🎓 Example Session

```
You: "A story about a friendly robot learning to make friends"

AI: [Generates Setup]
"In a bright, bustling city filled with tall buildings and busy streets, 
there lived a small robot named Bolt..."

You: ✅ Looks good! Continue

AI: [Generates Rising Action]
"One sunny morning, Bolt ventured to the park where children played..."

You: 🔄 Make it funnier

AI: [Regenerates with humor]
"One sunny morning, Bolt decided to visit the park. But there was one 
tiny problem - his wheels squeaked SO LOUDLY..."

You: ✅ Perfect! Continue

... and so on until the story is complete!
```

## ❓ FAQ

**Q: Can I specify character names?**
A: The AI decides character names based on your request. If you say "a mouse named Jerry", it will try to use "Jerry", but the LLM has freedom to be creative!

**Q: How long are the stories?**
A: Typically 200-400 words total, perfect for bedtime (1-3 minutes reading time).

**Q: Can I save my stories?**
A: Yes! Click the "📥 Download Story" button when complete.

**Q: What if I don't like a section?**
A: Just click "🔄 Regenerate" or use "✏️ Request Specific Changes" to modify it!

## 🙏 Credits

Built as a demonstration of interactive AI storytelling using:
- LangGraph for state management
- OpenAI for generation
- Streamlit for the interface

---

**Happy Storytelling!** 🌙✨

