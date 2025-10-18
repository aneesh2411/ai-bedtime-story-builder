# 🌙 Interactive Bedtime Story Builder

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://python.org)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.6.10+-green.svg)](https://langchain-ai.github.io/langgraph/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40.0+-red.svg)](https://streamlit.io)
[![OpenAI](https://img.shields.io/badge/OpenAI-gpt--3.5--turbo-purple.svg)](https://openai.com)

An interactive bedtime storytelling system powered by **LangGraph** and **OpenAI**, featuring an **AI Judge** for quality assurance and **content safety** for children ages 5-10.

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
🔒 Content Safety Check (OpenAI Moderation)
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
└── .env                    # OPENAI_API_KEY
```

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/aneesh2411/ai-bedtime-story-builder.git
cd ai-bedtime-story-builder
```

### 2. Install Dependencies

```bash
# Using uv (recommended)
uv sync

# Or using pip
pip install -r requirements.txt
```

### 3. Set Up API Key

Create a `.env` file:

```bash
echo "OPENAI_API_KEY=your-openai-api-key-here" > .env
```

### 4. Run the Application

```bash
# Option 1: Using main.py
python main.py

# Option 2: Direct streamlit
streamlit run src/app.py

# Option 3: Using convenience script (Unix/Mac)
./start.sh
```

The application will open in your web browser at `http://localhost:8501`.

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

## 🔒 Content Safety

This system implements **comprehensive content safety** specifically designed for children's bedtime stories:

- **Input Screening**: Blocks inappropriate requests before generation
- **Output Monitoring**: Checks all generated content
- **OpenAI Moderation API**: Industry-standard safety checks
- **Custom Rules**: Bedtime-specific content filtering
- **Zero Cost**: Moderation API is free

**Safety Categories Checked**:
- Violence, hate speech, harassment
- Self-harm, sexual content
- Age-inappropriate themes
- Custom bedtime rules (no scary/horror content)

## ⚖️ AI Judge System

The AI Judge evaluates stories across **7 quality dimensions**:

| Dimension | Weight | Description |
|-----------|--------|-------------|
| **Creativity** | 15% | Imagination and originality |
| **Moral Value** | 15% | Positive lessons and values |
| **Language Simplicity** | 15% | Age-appropriate clarity |
| **Emotional Tone** | 15% | Gentle and comforting |
| **Engagement** | 15% | Child will enjoy it |
| **Safety** | 15% | No fear/violence |
| **Coherence** | 10% | Clear structure |

**Automatic Improvement**: If score < 80/100, judge automatically generates an improved version.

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
- LangGraph creates a linear workflow with 6 nodes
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

**Q: Is my data safe?**
A: Yes! All content is screened for safety, and no personal data is stored.

## 📈 Performance & Cost

- **Model**: gpt-3.5-turbo only
- **Typical story length**: 200-400 words (1-3 min reading time)
- **Cost per story**: ~$0.015-0.03
- **Generation time**: 20-40 seconds for complete story + evaluation
- **Safety checks**: < 1 second added latency

## 🤝 Contributing

This is an assignment submission, but suggestions are welcome! Feel free to:
- Report issues
- Suggest improvements
- Fork for your own projects

## 📄 License

This project is created for educational purposes as part of an AI Agent Deployment Engineer assignment.

## 🙏 Credits

Built as a demonstration of interactive AI storytelling using:
- **LangGraph** for state management
- **OpenAI** for generation and safety
- **Streamlit** for the interface

---

**Happy Storytelling!** 🌙✨

[![GitHub stars](https://img.shields.io/github/stars/aneesh2411/ai-bedtime-story-builder?style=social)](https://github.com/aneesh2411/ai-bedtime-story-builder)
[![GitHub forks](https://img.shields.io/github/forks/aneesh2411/ai-bedtime-story-builder?style=social)](https://github.com/aneesh2411/ai-bedtime-story-builder)
