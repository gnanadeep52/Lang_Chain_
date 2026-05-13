# Tavily-Powered Chatbot — LangChain Agent + Gemini

CLI chatbot that uses a LangChain agent to decide when to call **Tavily web search** and when to answer from the LLM directly, with cleaned responses and short conversation memory.

> Skills: LangChain tool calling, Tavily integration, Gemini, conversation state.

## Features

- Uses `ChatGoogleGenerativeAI` with `gemini-2.5-flash`.
- Integrates `TavilySearch` as a tool (max 3 results).
- Normalizes content formats from agent responses to clean text.
- Maintains trimmed history (last N turns) for conversational context.
- Simple CLI UX: `/exit` to quit, `/clear` to clear history.

## Run

```bash
pip install -r requirements.txt

# .env
GOOGLE_API_KEY=your_key
TAVILY_API_KEY=your_tavily_key

python chatbot.py
```
