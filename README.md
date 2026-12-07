# LangGraph AI Research Assistant

An AI-powered research assistant built with **LangGraph, LangChain, Groq, Qwen, and Tavily**. It intelligently decides whether a question requires web search and generates answers using either its LLM knowledge or retrieved web information.

## Features

- Intelligent question routing using an LLM.
- Conditional workflows with LangGraph.
- Direct answers for general questions.
- Web search using Tavily for questions requiring current information.
- Answer generation using Qwen through Groq.
- Displays source titles and URLs alongside search-based answers.

## Architecture

```text
             User Question
                   |
                   v
          Analyze Question
             (Qwen LLM)
                   |
                   v
          Conditional Router
             /         \
            /           \
       Direct          Search
       Answer          Tavily
          |               |
          |               v
          |          Search Results
          |               |
          +-------+-------+
                  |
                  v
           Generate Answer
              (Qwen LLM)
                  |
                  v
             Final Answer
                  |
                  v
             Show Sources
          (when searched)
```

## Technology Stack

- Python
- LangGraph
- LangChain
- Groq API
- Qwen LLM
- Tavily Search
- uv

## Project Structure

```text
langgraph-ai-research-assistant/
│
├── src/
│   ├── __init__.py
│   ├── graph.py
│   ├── nodes.py
│   ├── state.py
│   └── tools.py
│
├── .env
├── .gitignore
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd langgraph-ai-research-assistant
```

2. Install dependencies:

```bash
uv sync
```

3. Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

4. Run the application:

```bash
uv run python main.py
```

## How It Works

1. The user submits a question.
2. The LLM analyzes whether web search is required.
3. LangGraph routes the workflow conditionally.
4. Tavily retrieves web results when necessary.
5. The LLM generates the final response.
6. Source titles and URLs are displayed for web-search answers.

## Future Improvements

- Better source citations and answer evaluation.
- Conversation memory.
- Streaming responses.
- Improved error handling.

## Author

**Jaidul Islam**

GitHub: [Your GitHub Profile](https://github.com/)

