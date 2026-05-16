# =========================================================
# FILE:
# src/rag/rag_engine.py
# =========================================================

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)

from langchain_community.vectorstores import (
    Chroma
)


class RAGEngine:

    def __init__(self):

        self.embedding_model = (
            HuggingFaceEmbeddings(

                model_name=
                "sentence-transformers/all-MiniLM-L6-v2"
            )
        )

        self.text_splitter = (
            RecursiveCharacterTextSplitter(

                chunk_size=500,

                chunk_overlap=100
            )
        )

        self.vector_store = None

    # =====================================================
    # CREATE CHUNKS
    # =====================================================

    def create_chunks(
        self,
        resumes
    ):

        documents = []

        for resume in resumes:

            chunks = self.text_splitter.split_text(

                resume["content"]
            )

            for index, chunk in enumerate(chunks):

                documents.append({

                    "text": chunk,

                    "metadata": {

                        "file_name":
                        resume["file_name"],

                        "chunk_id":
                        index,

                        # IMPORTANT
                        # Store FULL resume

                        "full_content":
                        resume["content"]
                    }
                })

        return documents

    # =====================================================
    # VECTOR STORE
    # =====================================================

    def create_vector_store(
        self,
        documents
    ):

        texts = [

            doc["text"]

            for doc in documents
        ]

        metadatas = [

            doc["metadata"]

            for doc in documents
        ]

        self.vector_store = Chroma.from_texts(

            texts=texts,

            embedding=self.embedding_model,

            metadatas=metadatas,

            persist_directory="vector_store"
        )

        print(
            "Vector database created successfully"
        )

    # =====================================================
    # SEARCH
    # =====================================================

    def search(
        self,
        query,
        top_k=20
    ):

        results = self.vector_store.similarity_search(

            query,

            k=top_k
        )

        return results