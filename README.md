# LangChain ReAct Agent with Web Search & Conversation Memory

A **tool-calling conversational agent** built with LangChain that uses a ReAct (Reason + Act) pattern — autonomously deciding when to search the web via Tavily and when to answer from context — with persistent conversation history and clean multi-turn dialogue.

> **Skills demonstrated:** LangChain agents · ReAct pattern · Tool-calling · Tavily web search · Conversation memory · Gemini LLM integration

---

## What It Does

The agent receives any question and decides on its own:
- **Answer directly** if the information is in its training knowledge
- **Search the web** (via Tavily) if the question needs current or specific external data
- **Remember context** across multiple turns (up to 10 exchanges by default)

This mirrors how production AI assistants work — tool use is autonomous, not hardcoded.

---

## Architecture

```
User Input
    ↓
Trim Conversation History    ← Keep last 10 turns (20 messages)
    ↓
LangChain ReAct Agent        ← Gemini 2.5 Flash + tool-calling
    ↓
  ┌────────────────────────└
  ↓  Tool: TavilySearch      ← Called when agent needs live web data
  ↓  (max 3 results per query)
  └────────────────────────┐
    ↓
Extract Clean Text           ← Normalize response (handles dict/BaseMessage/list content)
    ↓
Print Answer + Update History
```

---

## Tech Stack

| Component           | Technology |
|---------------------|------------|
| Agent Framework     | LangChain `create_agent` (ReAct pattern) |
| LLM                 | Google Gemini 2.5 Flash (`gemini-2.5-flash`) |
| Web Search Tool     | Tavily Search API (max 3 results) |
| Conversation Memory | Rolling history list (trimmed to last 10 turns) |
| Response Parsing    | Custom `content_to_text` normalizer (handles all LangChain response formats) |
| Language            | Python 3.10+ |

---

## Project Structure

```
Lang_Chain_/
├── chatbot.py          # Full agent: LLM setup, tool binding, conversation loop, response parsing
├── requirements.txt    # Dependencies
└── .gitignore
```

---

## Setup & Run

```bash
# 1. Clone and install
git clone https://github.com/gnanadeep52/Lang_Chain_.git
cd Lang_Chain_
pip install -r requirements.txt

# 2. Set API keys in .env
echo "GOOGLE_API_KEY=your_google_api_key" >> .env
echo "TAVILY_API_KEY=your_tavily_api_key" >> .env

# 3. Run
python chatbot.py
```

**Commands:**
- Type any question to chat
- `/clear` — clear conversation history
- `/exit` or `/quit` — stop the agent

---

## Example Interaction

```
> What is the latest version of LangChain?
AI: [searches Tavily] LangChain v0.3.x was released in...

> What did you just search for?
AI: I searched for the latest LangChain version to give you current information...

> /clear
(history cleared)
```

---

## Key Design Decisions

**Why ReAct instead of a fixed chain?**  
ReAct lets the agent reason about whether it needs a tool before calling it. A fixed chain always calls Tavily regardless — wasting API calls. ReAct only searches when the question genuinely needs external data.

**Why custom response normalization?**  
LangChain agent responses can come back as strings, dicts, lists of content parts, or BaseMessage objects depending on the model and version. The `content_to_text` function handles all formats cleanly — preventing crashes on unexpected response shapes.

**Why trim history to 10 turns?**  
LLM context windows are finite and expensive. Keeping only the last 10 exchanges preserves conversational coherence while preventing token overflow on long sessions.

---

## References
- [LangChain Agent Documentation](https://python.langchain.com/docs/modules/agents/)
- [Tavily Search API](https://tavily.com/)
- [Google Gemini via LangChain](https://python.langchain.com/docs/integrations/chat/google_generative_ai/)
