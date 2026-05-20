from duckduckgo_search import DDGS

def research_agent(query):

    results = DDGS().text(
        query,
        max_results=5
    )

    output = []

    for r in results:

        output.append(
            f"""
Title: {r['title']}
Content: {r['body']}
"""
        )

    return "\n".join(output)