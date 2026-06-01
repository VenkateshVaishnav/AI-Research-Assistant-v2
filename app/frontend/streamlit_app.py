import uuid

import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000/api"


st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🤖",
    layout="wide"
)

if "session_id" not in st.session_state:

    st.session_state.session_id = str(
        uuid.uuid4()
    )


st.title(
    "🤖 AI Research Assistant"
)

st.caption(
    "RAG + LangGraph + Ollama + ChromaDB + MLflow"
)

tab1, tab2 = st.tabs(
    [
        "📄 Upload",
        "💬 Chat"
    ]
)

# ==================================================
# UPLOAD TAB
# ==================================================

with tab1:

    st.subheader(
        "Upload PDF"
    )

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"]
    )

    if st.button(
        "Upload PDF",
        use_container_width=True
    ):

        if uploaded_file is None:

            st.warning(
                "Please select a PDF file."
            )

        else:

            try:

                files = {

                    "file": (
                        uploaded_file.name,
                        uploaded_file,
                        "application/pdf"
                    )
                }

                with st.spinner(
                    "Uploading PDF..."
                ):

                    response = requests.post(
                        f"{API_URL}/upload",
                        files=files
                    )

                if response.status_code == 200:

                    st.success(
                        response.json().get(
                            "message",
                            "Upload successful"
                        )
                    )

                else:

                    st.error(
                        response.text
                    )

            except Exception as e:

                st.error(
                    str(e)
                )

    st.divider()

    st.subheader(
        "Index Website URL"
    )

    url = st.text_input(
        "Enter URL"
    )

    if st.button(
        "Index URL",
        use_container_width=True
    ):

        if not url:

            st.warning(
                "Please enter a URL."
            )

        else:

            try:

                with st.spinner(
                    "Indexing URL..."
                ):

                    response = requests.post(

                        f"{API_URL}/url",

                        json={
                            "url": url
                        }
                    )

                if response.status_code == 200:

                    st.success(
                        response.json().get(
                            "message",
                            "URL indexed successfully"
                        )
                    )

                else:

                    st.error(
                        response.text
                    )

            except Exception as e:

                st.error(
                    str(e)
                )

# ==================================================
# CHAT TAB
# ==================================================

with tab2:

    st.subheader(
        "Ask Research Question"
    )

    query = st.text_area(
        "Question",
        height=120
    )

    if st.button(
        "Research"
    ):

        if not query:

            st.warning(
                "Please enter a question."
            )

        else:

            try:

                with st.spinner(
                    "Running research workflow..."
                ):

                    response = requests.post(

                        f"{API_URL}/query",

                        json={

                            "query": query,

                            "session_id":
                            st.session_state.session_id
                        }
                    )

                if response.status_code != 200:

                    st.error(
                        response.text
                    )

                else:

                    result = (
                        response.json()
                    )

                    st.success(
                        "Completed"
                    )

                    # =====================
                    # Answer
                    # =====================

                    st.subheader(
                        "Answer"
                    )

                    st.write(

                        result.get(
                            "answer",
                            "No answer generated."
                        )
                    )

                    # =====================
                    # Confidence
                    # =====================

                    confidence = float(

                        result.get(
                            "confidence",
                            0
                        )
                    )

                    st.subheader(
                        "Confidence"
                    )

                    st.progress(
                        confidence
                    )

                    st.metric(
                        "Confidence Score",
                        f"{confidence:.2f}"
                    )

                    # =====================
                    # Sources
                    # =====================

                    st.subheader(
                        "Sources"
                    )

                    citations = result.get(
                        "citations",
                        []
                    )

                    if len(
                        citations
                    ) == 0:

                        st.info(
                            "No citations available."
                        )

                    else:

                        displayed = set()

                        for citation in citations:

                            # ----------------
                            # Citation Dict
                            # ----------------

                            if isinstance(
                                citation,
                                dict
                            ):

                                source = citation.get(
                                    "source",
                                    "Unknown Source"
                                )

                                source_type = citation.get(
                                    "source_type",
                                    "unknown"
                                )

                                chunk_id = citation.get(
                                    "chunk_id",
                                    "N/A"
                                )

                            # ----------------
                            # Citation String
                            # ----------------

                            else:

                                source = str(
                                    citation
                                )

                                source_type = "unknown"

                                chunk_id = "N/A"

                            if source in displayed:

                                continue

                            displayed.add(
                                source
                            )

                            with st.expander(
                                source
                            ):

                                st.write(
                                    f"Type: {source_type}"
                                )

                                st.write(
                                    f"Chunk ID: {chunk_id}"
                                )

                                if source.startswith(
                                    "http"
                                ):

                                    st.markdown(
                                        f"[Open Source]({source})"
                                    )

                    # =====================
                    # Debug
                    # =====================

                    with st.expander(
                        "Raw Response"
                    ):

                        st.json(
                            result
                        )

            except Exception as e:

                st.error(
                    str(e)
                )