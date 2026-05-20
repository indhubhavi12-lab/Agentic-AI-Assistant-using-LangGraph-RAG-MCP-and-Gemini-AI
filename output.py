from ddgs import DDGS
from datetime import datetime

def research_agent(query):
    results = DDGS().text(query, max_results=5)
    output = []
    for r in results:
        output.append(
            f"Title: {r['title']}\nContent: {r['body']}"
        )
    return "\n\n".join(output)

def save_to_file(query, results, filename="output.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Query: {query}\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        f.write(results)
    print(f"Results saved to {filename}")

if __name__ == "__main__":
    query = "LangGraph AI agents"
    print(f"Searching for: {query}\n")

    results = research_agent(query)
    print(results)
    print()

    save_to_file(query, results)
