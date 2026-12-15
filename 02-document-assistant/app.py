
from pathlib import Path
import streamlit as st

from rag_engine import (
    ingest_document,
    ask_question,
    get_indexed_documents,
    delete_document
)


BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_DIR = BASE_DIR / "documents"
DOCUMENT_DIR.mkdir(exist_ok=True)

st.set_page_config(
    page_title="AI Construction Document Assistant",
    page_icon="🏗️",
    layout="wide"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🏗️ AI Construction Document Assistant")

st.caption(
    "Local AI-powered construction document "
    "retrieval and analysis"
)

indexed_documents = get_indexed_documents()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Indexed Documents",
    len(indexed_documents)
)

col2.metric(
    "Indexed Chunks",
    sum(indexed_documents.values())
)

col3.metric(
    "AI Deployment",
    "Local"
)


with st.sidebar:

    st.header("Document Management")

    uploaded_files = st.file_uploader(
        "Upload construction documents",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button(
        "Process Documents",
        type="primary",
        use_container_width=True
    ):

        if not uploaded_files:
            st.warning("Please upload a PDF document.")

        else:
            for uploaded_file in uploaded_files:

                name = Path(uploaded_file.name).name
                file_path = DOCUMENT_DIR / name

                if name in get_indexed_documents():
                    st.warning(
                        f"{name} is already indexed. "
                        "Delete it before replacing it."
                    )
                    continue

                if file_path.exists():
                    st.warning(
                        f"{name} already exists locally."
                    )
                    continue

                try:
                    with st.spinner(
                        f"Processing {name}..."
                    ):
                        file_path.write_bytes(
                            uploaded_file.getbuffer()
                        )

                        result = ingest_document(file_path)

                    if result["status"] == "duplicate":
                        file_path.unlink(missing_ok=True)

                        st.warning(
                            f"{name}: duplicate content detected."
                        )

                    elif result["status"] == "name_conflict":
                        file_path.unlink(missing_ok=True)

                        st.warning(
                            f"{name}: document already exists."
                        )

                    else:
                        st.success(
                            f"{name}: "
                            f"{result['chunks']} chunks indexed."
                        )

                except Exception as e:
                    st.error(f"Processing failed: {e}")

                    if name not in get_indexed_documents():
                        file_path.unlink(missing_ok=True)

    st.divider()

    st.subheader("Indexed Documents")

    documents = get_indexed_documents()

    if documents:
        for name, chunks in documents.items():
            st.markdown(f"**📄 {name}**")
            st.caption(f"{chunks} indexed chunks")

        st.divider()

        selected_document = st.selectbox(
            "Select document to remove",
            list(documents.keys())
        )

        confirm_delete = st.checkbox(
            "Confirm document deletion"
        )

        if st.button(
            "Delete Document",
            disabled=not confirm_delete,
            use_container_width=True
        ):
            try:
                delete_document(selected_document)

                st.session_state.messages = []

                st.rerun()

            except Exception as e:
                st.error(f"Deletion failed: {e}")

    else:
        st.info("No documents indexed.")

    st.divider()

    st.subheader("System Information")

    st.write("Language Model: Qwen 2.5 7B")
    st.write("Embeddings: Nomic Embed Text")
    st.write("Vector Database: ChromaDB")
    st.write("Deployment: Local Ollama")


st.divider()

st.subheader("Document Assistant")

if st.button("Clear Conversation"):
    st.session_state.messages = []
    st.rerun()


def display_sources(sources):

    if not sources:
        return

    st.caption("Retrieved document references")

    for source in sources:
        with st.expander(
            f"Source {source['id']} — "
            f"{source['document']} | "
            f"Page {source['page']}"
        ):
            st.write(source["content"])


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        display_sources(
            message.get("sources", [])
        )


question = st.chat_input(
    "Ask a question about your construction documents...",
    disabled=not bool(documents)
)


if not documents:
    st.info(
        "Upload and process a PDF document "
        "to begin asking questions."
    )


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Analyzing documents..."):
                result = ask_question(question)

            st.markdown(result["answer"])

            display_sources(result["sources"])

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["answer"],
                "sources": result["sources"]
            })

        except Exception as e:
            st.error(f"Unable to generate an answer: {e}")


st.divider()

st.caption(
    "AI-generated responses require human verification "
    "before operational, contractual or safety decisions."
)
