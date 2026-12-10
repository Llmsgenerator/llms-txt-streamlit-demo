import streamlit as st

st.set_page_config(page_title="llms.txt Builder Demo", page_icon="📄")
st.title("llms.txt Builder — Demo")
st.write("AI assistants read websites through llms.txt — a simple Markdown file listing a site's pages with one-line summaries.")
url = st.text_input("Website URL", "https://example.com")
if st.button("Build sample llms.txt"):
    lines = [
        "# Example Site",
        "",
        "> A short description of what the site does.",
        "",
        "## Pages",
        "",
        f"- [{url}]({url}): The homepage.",
        f"- [{url}/about]({url}/about): About the site.",
        f"- [{url}/blog]({url}/blog): Blog posts and guides.",
    ]
    st.code("\n".join(lines), language="markdown")
st.markdown("Build the real file in seconds at [LLMS.txt Generator](https://llmsgenerate.com/) — free, no sign-up.")
