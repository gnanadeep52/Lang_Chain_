# LangChain

## What is LangChain?

LangChain is a framework that helps developers build generative AI applications using LLMs. It provides a structured way to incorporate prompts and generate responses from LLMs, making it easier to build intelligent and interactive applications.

It helps chain together LLM calls and external tools to create more advanced use cases like chatbots, retrieval-augmented generation (RAG), agents, and more.

## Why use LangChain?

Seamless integration with LLMs like OpenAI, Anthropic, Hugging Face
Structured workflows using Chains and Agents
Built-in support for memory, retrievers, and embeddings
Ideal for document-based Q&A (RAG) and autonomous agents


## Key Use Cases

Conversational chatbots

Retrieval-based Q&A from documents

Autonomous agents

Summarization and content pipelines


## Basic Terminology

Chain: A sequence of steps involving models and tools

Agent: A decision-making unit that chooses which tools to use

Tool: An external function or utility the agent can call

Prompt: The instruction or input provided to the LLM


## Core Concepts
 
Creating and Formatting Prompts

LangChain uses PromptTemplate to help dynamically build and reuse prompts.
 Prompts are the instructions sent to an LLM, and formatting them clearly is key for consistent results.

## Why use prompt templates?
Makes prompt building reusable and modular

Easy to plug in user input or variables

Clean separation between logic and content


## LLMs
Large Language Models (LLMs) are AI systems trained to understand and generate human-like text. In LangChain, LLMs are used to interpret prompts, perform reasoning, and generate useful responses.

## Key Features of LLMs in LangChain
Text generation based on prompts
Question answering
Summarization and translation
Integration with tools and memory


## Chains

Chains in LangChain are like a recipe: they organize a sequence of steps that take an input (like a user question) and process it through one or more stages using prompts, models, tools, or memory.

You can think of a chain as a pipeline that: - Receives a question - Passes it through a prompt - Gets a response from an LLM - (Optionally) adds memory or external tools - Returns the final answer


- SimpleChain
A basic chain that has only one step — it sends a prompt to a model and gets a response.

- SequentialChain
A multi-step chain where the output of one step is the input for the next.

## Agents

## What is an Agent?
An agent in LangChain is like a smart assistant that can decide what actions to take to answer a user's question. Unlike a chain that follows a fixed path, an agent can choose from multiple tools depending on the prompt.

## Tools and Toolkits

Tools are external functions or services that agents can use to get work done. Common tools include: - Web Search (Google SerpAPI, Bing, Tavily) - Calculator - Python REPL Tool - Web Scraping Tool - API Call Agent

## Agent Types

Zero-shot ReAct: Decides what tool to use based only on the prompt.
Conversational Agent: Maintains memory of previous conversations.
Self-Ask with Search: Breaks big questions into smaller ones and uses tools to answer step-by-step.


# Lang_Chain — simple Tavily + Google GenAI chatbot

This repository contains a small example chatbot that demonstrates using a Google Generative AI LLM (via `langchain_google_genai`) together with a web-search tool (`TavilySearch`) inside a LangChain-style agent.


The included `chatbot.py` is a lightweight CLI: it keeps a short in-memory conversation history, sends user messages to the agent, and prints a plain assistant reply.




## Flow Diagram

```mermaid

flowchart TD
    A[🧑‍💬 User type a question] --> B[🤖 Agent sends it to Gemini LLM]
    B --> C{Gemini decides}
    C -->|Knows answer| D[🧠 Respond directly]
    C -->|Doesn't know| E[🌐 Call TavilySearch]
    E --> F[🔎 Tavily returns top 3 web results]
    F --> G[🧩 Gemini reads and summarizes results]
    D --> H[🧹 Helper cleans response text]
    G --> H
    H --> I[💬 Printed as 'AI: <final answer>']
    I --> J[🧠 Stored in memory for follow-ups]
```
