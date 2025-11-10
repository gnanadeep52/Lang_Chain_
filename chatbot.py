import os
from dotenv import load_dotenv
from typing import Any, List, Dict, Iterable

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langchain_core.messages import BaseMessage

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not GOOGLE_API_KEY:
    raise RuntimeError("Missing GOOGLE_API_KEY in .env")
if not TAVILY_API_KEY:
    raise RuntimeError("Missing TAVILY_API_KEY in .env (required for Tavily tool)")

# LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.5,   
)

# Tavily tool (max 3 results)
tools = [TavilySearch(max_results=3)]

# Agent that can decide to call TavilySearch
agent = create_agent(model=llm, tools=tools)

# helpers
def _parts_to_text(parts: Iterable[Any]) -> str:
    """Join a list of content parts into plain text (ignore extras/signatures)."""
    out = []
    for p in parts:
        if isinstance(p, str):
            out.append(p)
        elif isinstance(p, dict):
            # common part format: {"type":"text","text":"...","extras":{...}}
            t = p.get("text")
            if isinstance(t, str):
                out.append(t)
        elif isinstance(p, BaseMessage):
            out.append(content_to_text(p.content))
    return "\n".join(s for s in out if s)

def content_to_text(content: Any) -> str:
    """Normalize any message.content shape to a clean string."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return _parts_to_text(content)
    if isinstance(content, dict):
        t = content.get("text")
        if isinstance(t, str):
            return t
    return str(content)

def extract_text_from_response(resp: Any) -> str:
    """
    Works for both dict-shaped agent returns and BaseMessage objects.
    Returns only clean text (no signatures/metadata).
    """
    # Case A: dict with "messages"
    if isinstance(resp, dict) and "messages" in resp:
        msgs = resp["messages"]
        last = msgs[-1] if isinstance(msgs, list) and msgs else msgs
        if isinstance(last, BaseMessage):
            return content_to_text(last.content)
        if isinstance(last, dict):
            return content_to_text(last.get("content"))
        return content_to_text(last)

    # Case B: dict with "output"
    if isinstance(resp, dict) and "output" in resp:
        return content_to_text(resp["output"])

    # Case C: a single BaseMessage
    if isinstance(resp, BaseMessage):
        return content_to_text(resp.content)

    # Fallback
    return content_to_text(resp)

def trim_history(history: List[Dict[str, str]], max_turns: int = 10) -> List[Dict[str, str]]:
    """Keep at most the last `max_turns` exchanges (user+assistant pairs)."""
    return history[-2 * max_turns :]


def main():
    print("Tavily Chatbot ready! Type a question (or /exit).")
    print("(uses Tavily for web search when needed; prints clean text only)\n")

    history: List[Dict[str, str]] = []

    while True:
        try:
            user = input("> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nbye!")
            break

        if not user:
            continue
        if user.lower() in ("/exit", "/quit"):
            print("bye!")
            break
        if user.lower() == "/clear":
            history.clear()
            print("(history cleared)")
            continue

        # Build message list: recent history + new user message
        msgs = trim_history(history) + [{"role": "user", "content": user}]

        try:
            resp = agent.invoke({"messages": msgs})
            ai_text = extract_text_from_response(resp)
            print(f"AI: {ai_text}")
            # Update history with the clean text only
            history.append({"role": "user", "content": user})
            history.append({"role": "assistant", "content": ai_text})
        except Exception as e:
            print(f"(error) {e}")

if __name__ == "__main__":
    main()