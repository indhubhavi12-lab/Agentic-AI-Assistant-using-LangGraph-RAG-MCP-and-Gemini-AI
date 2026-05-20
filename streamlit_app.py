import streamlit as st
from ddgs import DDGS
from datetime import datetime

st.set_page_config(
    page_title="Agentic AI Research Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Agentic AI Research Assistant")
st.caption("Powered by DuckDuckGo Search · Built with LangGraph + Streamlit")

st.divider()

query = st.text_input(
    "Enter your research query",
    placeholder="e.g. LangGraph AI agents, RAG pipeline, MCP tools..."
)

col1, col2 = st.columns([1, 4])
with col1:
    max_results = st.selectbox("Max results", [3, 5, 10], index=1)
with col2:
    search_clicked = st.button("🔍 Search", use_container_width=False)

if search_clicked and query.strip():
    with st.spinner("Searching..."):
        try:
            results = DDGS().text(query.strip(), max_results=max_results)
            results = list(results)
        except Exception as e:
            st.error(f"Search failed: {e}")
            results = []

    if results:
        st.success(f"Found {len(results)} results for **{query}**")
        st.divider()

        output_lines = [
            f"Query: {query}",
            f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "=" * 60,
            ""
        ]

        for i, r in enumerate(results, 1):
            st.markdown(f"### {i}. {r['title']}")
            st.write(r["body"])
            if r.get("href"):
                st.markdown(f"[Read more]({r['href']})")
            st.divider()

            output_lines.append(f"[{i}] {r['title']}")
            output_lines.append(f"URL: {r.get('href', 'N/A')}")
            output_lines.append(f"Content: {r['body']}")
            output_lines.append("")

        file_content = "\n".join(output_lines)
        st.download_button(
            label="📥 Download Results as .txt",
            data=file_content,
            file_name=f"research_output_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain"
        )

    else:
        st.warning("No results found. Try a different query.")

elif search_clicked and not query.strip():
    st.warning("Please enter a search query.")
