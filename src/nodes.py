from src.tools import search_tool
from langchain_groq import ChatGroq
from src.state import AgentState
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0,
    max_tokens=400
)

def analyze_question(state: AgentState):
    question = state["question"]

    prompt = f"""
    Decide whether this question requires a web search.

    Question: {question}

    Return only YES or NO.
    """

    response = llm.invoke(prompt)

    search_required = response.content.strip().upper() == "YES"

    print(f"\n[ROUTER] Search required: {search_required}")

    return {"search_required": search_required}


def search_web(state: AgentState):
    question = state["question"]

    print("\n[TOOL] Searching the web using Tavily...")

    results = search_tool.invoke({"query": question})

    print("[TOOL] Search completed successfully!")

    # Extract individual search results
    articles = results.get("results", [])

    # Convert articles into text for the LLM
    search_results = str(articles)

    # Extract URLs
    sources = [
    {
        "title": article.get("title", "Untitled"),
        "url": article["url"]
    }
    for article in articles
    if article.get("url")
]

    return {
        "search_results": search_results,
        "sources": sources
    }

def generate_answer(state: AgentState):
    question = state["question"]
    search_results = state["search_results"]

    if search_results:
        prompt = f"""
        Answer the user's question using the web search results below.

        Question: {question}

        Web Search Results:
        {search_results}

        Give a clear, accurate, and well-structured answer.
        If the results don't contain enough information, say so.
        """
    else:
        prompt = f"""
        Answer the user's question using your own knowledge.

        Question: {question}

        Give a clear and easy-to-understand answer.
        """

    response = llm.invoke(prompt)

    return {"answer": response.content}