# 🚀 Agent Orchestrator

### 🧠 LLM-Powered AI Agent with Dynamic Tool Calling

> A modular AI agent that intelligently selects and executes tools in real time using LLM reasoning and structured outputs.

---

## ✨ Overview

**Agent Orchestrator** is a lightweight AI agent system that demonstrates how modern LLMs can:

* Understand user intent
* Decide which tool to use
* Execute actions dynamically
* Return structured responses

This project showcases the core idea behind **autonomous AI agents** used in real-world systems.

---

## ⚡ Features

* 🧠 **LLM-driven decision making**
* 🛠️ **Dynamic tool selection & execution**
* 📦 **Structured JSON outputs**
* 🔁 **Retry mechanism for robustness**
* 🧩 **Modular & extensible design**
* 💻 **Simple CLI interface**

---

## 🏗️ Architecture

```text
User Input → LLM Agent → Tool Selection → Tool Execution → Structured Output
```

---

## 📂 Project Structure

```text
agent.py   → Core agent logic (LLM + decision making)
tools.py   → Tool implementations (calculator, weather)
utils.py   → Retry mechanism
main.py    → CLI interface
```

---

## ▶️ Getting Started

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Set your API key

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

### 3️⃣ Run the agent

```bash
python main.py
```

---

## 💡 Example Usage

### 🔢 Calculator

```text
Input: 2+3*10
Output: 32
```

### 🌦️ Weather

```text
Input: weather chennai
Output:
{
  "city": "Chennai",
  "temperature": "30°C",
  "condition": "Sunny"
}
```

---

## 🧠 How It Works

1. User enters a query
2. LLM analyzes intent
3. Agent selects the appropriate tool
4. Tool executes the request
5. Output is returned in structured JSON

---

## 🔮 Future Improvements

* 🌐 Add web search tool
* 🧾 Add file/document reader
* 🧠 Add conversational memory
* 🔗 Multi-step reasoning (chain-of-thought execution)
* 🌍 Deploy as API / web app

---

## 🎯 Why This Project Matters

This project demonstrates key concepts used in:

* AI agents (AutoGPT, LangChain, etc.)
* Tool-augmented LLMs
* Real-world AI systems

---

## 👩‍💻 Author

**Lipika Parida**
Aspiring AI Engineer | Building intelligent systems 🚀

---

## ⭐ If you like this project

Give it a star ⭐ and feel free to fork it!
