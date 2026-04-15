# 🛒 AI-Powered Conversational E-commerce Assistant

An intelligent, conversational shopping assistant that mimics real-world e-commerce chatbots.
Built using modern AI + backend technologies, this system enables users to search products, place orders, track them, and interact naturally through a chat interface.

---

## 🚀 Overview

This project is a **full-stack AI-driven chatbot system** designed to behave like a real shopping assistant found in modern e-commerce platforms.

Instead of relying on hardcoded flows, the system uses:

* **LLM-powered reasoning (Gemini)**
* **Tool-based execution (LangChain)**
* **Database-backed decisions (SQLite)**

The chatbot understands user intent, handles vague queries, supports follow-ups, and performs real actions like ordering and tracking.

---

## ✨ Key Features

### 🧠 Intelligent Conversational AI

* Understands natural language queries
* Handles vague inputs like:

  * *"something good under 50k"*
  * *"best phone"*
* Provides contextual recommendations

---

### 🔁 Context-Aware Follow-Ups

* Maintains session memory
* Supports queries like:

  * *"which one is cheaper?"*
  * *"buy second one"*
* Uses previous results for reasoning

---

### 🛍 Product Search & Recommendations

* Fetches real products from database
* Applies:

  * category detection
  * price filtering
  * ranking logic
* Returns structured product suggestions

---

### 📦 Order Management

* Place orders using natural language
* Track orders using user ID
* Order status progression:

  * placed → shipped → out_for_delivery → delivered

---

### ⚙️ Tool-Based Agent Execution

* Uses LangChain tools:

  * `search_products`
  * `create_order`
  * `get_orders`
* Ensures no hallucinated data (DB = source of truth)

---

### 📊 Structured Logging System

Clean terminal logs showing full system flow:

```
[CHAT_ROUTE] → Incoming query
[AGENT] → Processing query
[TOOLS] → Tool execution
[PRODUCT_SERVICE] → DB interaction
[AGENT] → Final response
```

---

## 🏗️ Tech Stack

| Layer    | Technology                       |
| -------- | -------------------------------- |
| Backend  | FastAPI                          |
| Frontend | Streamlit                        |
| AI/Agent | LangChain                        |
| LLM      | Google Gemini (gemini-2.5-flash) |
| Database | SQLite                           |
| ORM      | SQLAlchemy                       |

---

## 📁 Project Structure

```
backend/
│
├── main.py                # FastAPI entry point
│
├── database/
│   ├── db.py             # DB connection
│   ├── models.py         # SQLAlchemy models
│   ├── schemas.py        # Pydantic schemas
│
├── agents/
│   ├── agent.py          # Main LLM agent
│   ├── tools.py          # Tool definitions
│   ├── product_agent.py  # Product logic (legacy)
│   ├── order_agent.py    # Order logic (legacy)
│   ├── supervisor.py     # Routing (unused)
│
├── services/
│   ├── product_service.py  # Product logic
│   ├── order_service.py    # Order logic
│   ├── user_service.py     # User handling
│
├── routes/
│   ├── chat.py           # Chat endpoint
│   ├── auth.py           # Login endpoint
│   ├── products.py       # Product APIs
│   ├── orders.py         # Order APIs
│
├── utils/
│   ├── logger.py         # Logging system
│
frontend/
│   ├── app.py            # Streamlit UI
│
data/
│   ├── sample_products.json
│
run.py                    # Runs backend + frontend
```

---

## ⚙️ Setup Instructions

### 1) Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 2)  Setup Environment Variables

Create `.env` file:

```
GEMINI_API_KEY=your_api_key_here
```

---

### 3)  Load Sample Data

```bash
python load_data.py
```

---

### 4)  Run Application

```bash
python run.py
```

---

## 💬 Example Queries

Try these in the chat:

```
show laptops
show mobile phones
something good under 50000
which one is cheaper
buy second one
track my order
```

---

## 🧠 How It Works

1. User sends query via Streamlit UI
2. FastAPI `/chat` route receives request
3. LangChain agent processes query
4. Agent selects appropriate tool
5. Tool interacts with service layer
6. Service queries database
7. Result returned → formatted → shown to user

---

## ⚠️ Current Limitations

* Gemini free tier has strict request limits
* Some queries depend on keyword matching
* Follow-up understanding is partially rule-based
* Not fully optimized for large-scale production

---

## 🚀 Future Improvements

### 🤖 AI Enhancements

* Replace rule-based logic with full LLM reasoning
* Add vector search (RAG) for smarter recommendations
* Improve multi-turn memory handling

---

### 🛍 Product Intelligence

* Add filters:

  * brand
  * ratings
  * specs
* Personalized recommendations per user

---

### ⚡ Performance

* Async DB operations
* Caching frequent queries
* Reduce LLM calls

---

### 🎨 Frontend Improvements

* Product cards UI
* Image support
* Chat history persistence

---

## 📌 Why This Project Stands Out

* Combines **LLM + real database actions**
* Demonstrates **tool-based AI architecture**
* Shows **practical AI application (not just chatbot)**
* Built with **production-relevant stack**

---

## 👤 Janhvi Singh

Built as an advanced AI + full-stack project to simulate real-world e-commerce assistant behavior.

---

## ⭐ If you like this project

Give it a star ⭐ and consider extending it further!
