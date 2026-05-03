import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
from pydantic import BaseModel
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains.retrieval import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain

load_dotenv()


FAISS_PATH = os.path.join(os.path.dirname(__file__), "..", "FAISS_PATH")


embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db = FAISS.load_local(FAISS_PATH, embeddings,allow_dangerous_deserialization=True)

origins = ["*"]

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

retriever = db.as_retriever(search_kwargs={"k": 3})

SYSTEM_PROMPT = """You are a helpful assistant.
Use the following retrieved documents to answer the question. If you don't know the answer, say you don't know. 
Always use all available information from the retrieved documents to answer the question. Be concise and to the point.
context: {context}"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{input}")
])

qa_chain = create_stuff_documents_chain(llm,prompt)

rag_chain = create_retrieval_chain(retriever, qa_chain)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Welcome to the RAG Chatbot API!"}

@app.post("/query")
def query_endpoint(query: Query):
    response = rag_chain.invoke({"input": query.text})
    return {"answer": response.get("answer", "no answer found")}

