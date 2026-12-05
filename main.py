
import logging

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend.hybrid_rag import Enterprise
from backend.guardrails import validate_query

load_dotenv()

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


app = FastAPI(

    title="Enterprise IT Support Intelligence API",

    description=(
        "Hybrid RAG API for enterprise IT "
        "support and troubleshooting"
    ),

    version="1.0.0"
)


rag = None


@app.on_event("startup")
def startup_event():

    global rag

    try:

        logger.info("Initializing Hybrid RAG...")

        rag = Enterprise()

        logger.info("Hybrid RAG initialized successfully!")

    except Exception:

        rag = None

        logger.exception("RAG INITIALIZATION FAILED")


class QueryRequest(BaseModel):

    query: str = Field(
        min_length=1,
        max_length=1000
    )


@app.get("/")
def root():

    return {

        "application": (
            "Enterprise IT Support "
            "Intelligence Platform"
        ),

        "status": "running",

        "architecture": "Hybrid RAG",

        "retrieval": [
            "BM25 Keyword Search",
            "FAISS Dense Retrieval",
            "Reciprocal Rank Fusion"
        ]
    }


@app.get("/health")
def health():

    if rag is None:

        return {
            "status": "degraded",
            "rag_loaded": False
        }

    return {
        "status": "healthy",
        "rag_loaded": True
    }


@app.get("/knowledge-base")
def knowledge_base():

    if rag is None:

        raise HTTPException(
            status_code=503,
            detail="RAG system is not initialized."
        )

    return {

        "total_chunks": len(rag.documents),

        "retrieval_type": "Hybrid",

        "keyword_engine": "BM25",

        "semantic_engine": "FAISS"
    }


@app.post("/ask")
def ask_it_support(request: QueryRequest):

    if rag is None:

        raise HTTPException(
            status_code=503,
            detail="RAG system is not initialized."
        )

    query = request.query.strip()

    is_valid , message = validate_query( request.query)

    if not is_valid:

        raise HTTPException(
            status_code=400,
            detail= message
        )

    try:

        result = rag.generate_answer(query)

        return {

            "query": query,

            "answer": result["answer"],

            "sources": result["sources"]
        }

    except Exception:

        logger.exception("Error processing IT support query")

        raise HTTPException(
            status_code=500,
            detail="Unable to process your request. Please try again."
        )
