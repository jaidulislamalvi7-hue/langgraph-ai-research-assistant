from dotenv import load_dotenv

# Load API keys before importing the graph
load_dotenv()

from src.graph import graph

def main():
    print("\n===== AI Research Assistant =====")

    question = input("\nAsk me anything: ")

    initial_state = {
    "question": question,
    "search_required": False,
    "search_results": "",
    "sources": [],
    "answer": ""
    }

    result = graph.invoke(initial_state)

    print("\n===== Final Answer =====\n")
    print(result["answer"])

    print("\n===== Sources =====")

    for index, source in enumerate(result.get("sources", []), start=1):
        print(f"\n{index}. {source['title']}")
        print(f"   {source['url']}")

if __name__ == "__main__":
    main()
