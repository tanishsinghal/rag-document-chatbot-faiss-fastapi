# 📄 RAG Document Chatbot

A Retrieval-Augmented Generation (RAG) based chatbot that answers questions from your documents using **FAISS**, **LangChain**, **FastAPI**, and **Streamlit**.

---

## 🚀 Features

* 📚 Query your documents (PDF, TXT, etc.)
* ⚡ Fast semantic search using FAISS
* 🤖 AI-powered responses using Google Gemini
* 🌐 FastAPI backend for scalable APIs
* 💬 Streamlit chat-based frontend
* 🔍 Context-aware answers (RAG pipeline)

---

## 🏗️ Tech Stack

* **Backend:** FastAPI
* **Frontend:** Streamlit
* **LLM:** Google Gemini (via LangChain)
* **Vector DB:** FAISS
* **Embeddings:** Sentence Transformers (all-MiniLM-L6-v2)

---

## 📂 Project Structure

```
rag_chatbot/
│
├── backend/
│   ├── main.py
│   ├── index.py
│
├── faiss_index/
│   ├── index.faiss
│   ├── index.pkl
│
├── knowledge_base/
│   ├── webscraping.txt
│   ├── oops_java.pdf
│
├── frontend/
│   ├── app.py
│
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/rag-document-chatbot.git
cd rag-document-chatbot
```

---

### 2️⃣ Create virtual environment

```
conda create -n rag_env python=3.10 -y
conda activate rag_env
```

---

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Add environment variables

Create a `.env` file in `backend/`:

```
GOOGLE_API_KEY=your_api_key_here
```

---

### 5️⃣ Create FAISS index

```
python backend/index.py
```

---

### 6️⃣ Run backend

```
cd backend
uvicorn main:app --reload
```

---

### 7️⃣ Run frontend

```
streamlit run frontend/app.py
```

---

## 💡 Usage

1. Open Streamlit UI
2. Ask questions like:

   * "What is web scraping?"
   * "Explain OOP concepts in Java"
3. Get context-aware answers from your documents

---

## ⚠️ Notes

* Ensure FAISS index is created before running backend
* API must be running before starting frontend
* Do not share `.env` file publicly

---

## 🧠 Future Improvements

* Add source citations
* Implement reranking
* Add streaming responses
* Support file uploads
* Improve UI/UX

---

## 📜 License

This project is for educational purposes.

---

## 🙌 Acknowledgements

* LangChain
* FAISS
* HuggingFace
* Google Gemini
* Streamlit

---
IF you have any problem mail me at tanishsinghal31@gmail.com
