import streamlit as st
import tempfile
import os
from rag_pipeline import load_and_index_pdf, get_answer

st.set_page_config(page_title="RAG Document Q&A", page_icon="📄")

st.title("📄 Document Q&A with RAG")
st.markdown("Upload a PDF and ask questions about its content.")

uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    with st.spinner("Indexing your document... please wait"):
        vectorstore = load_and_index_pdf(tmp_path)
    
    st.success("✅ Document indexed! Ask your questions below.")

    question = st.text_input("Ask a question about the document:")

    if question:
        with st.spinner("Thinking..."):
            answer, sources = get_answer(vectorstore, question)
        
        st.markdown(f"### 💡 Answer:")
        st.write(answer)
        
        with st.expander("📚 Source chunks used to answer"):
            for i, doc in enumerate(sources):
                st.write(f"**Chunk {i+1}:**")
                st.write(doc.page_content)
    
    os.unlink(tmp_path)