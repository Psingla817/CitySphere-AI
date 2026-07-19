# 🌍 CitySphere AI

An **Agentic AI application** built with **LangChain**, **Mistral AI**, and **Streamlit** that demonstrates autonomous tool calling through custom AI tools.

The application equips a Large Language Model with specialized tools instead of hardcoding workflows. Based on the user's query, the agent reasons about the task, selects the appropriate tool, executes it, and generates a contextual response.

---

## 🚀 Overview

CitySphere AI demonstrates the fundamentals of **Agentic AI**, where an LLM is capable of making decisions and invoking external tools to retrieve real-world information.

The project integrates multiple APIs through custom LangChain tools and provides a conversational interface for querying weather information and city-specific news.

---

## ✨ Features

- 🤖 LangChain Agent with autonomous tool selection
- 🛠 Custom AI tools built using LangChain's `@tool`
- 🌤 Real-time weather information
- 📰 Latest city news retrieval
- 🧠 LLM-driven reasoning and tool invocation
- 💬 Natural language interaction
- 🎨 Modern Streamlit user interface

---

## 🧠 Agent Workflow

```text
                   User Query
                        │
                        ▼
                LangChain Agent
                        │
                Mistral AI Reasoning
                        │
        ┌───────────────┴───────────────┐
        ▼                               ▼
 Weather Tool                    News Tool
(OpenWeather API)            (Tavily Search)
        │                               │
        └───────────────┬───────────────┘
                        ▼
               AI Generated Response
                        │
                        ▼
                 Streamlit Interface
```

---

## ⚙️ How It Works

1. The user submits a query through the Streamlit interface.
2. The LangChain Agent analyzes the request.
3. The Mistral LLM determines whether a tool is required.
4. The agent selects the most appropriate tool.
5. The selected tool retrieves live information from an external API.
6. The LLM generates a natural language response using the retrieved data.

---

## 🛠 Custom AI Tools

### 🌤 Weather Tool

Retrieves live weather information for any city using the OpenWeather API.

**Returns**

- Current Temperature
- Weather Condition
- Humidity
- City & Country

---

### 📰 News Tool

Retrieves the latest news related to a city using Tavily Search.

**Returns**

- Latest Headlines
- Article Summaries
- Source Links
- Multiple News Results

---

## 💻 Technology Stack

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python |
| Frontend | Streamlit |
| Agent Framework | LangChain |
| Language Model | Mistral AI |
| Weather API | OpenWeather API |
| Search API | Tavily Search |
| Styling | HTML, CSS |

---

## 📂 Project Structure

```text
CitySphere-AI/
│
├── assets/
│   ├── background.png
│   └── city.png
│
├── styles/
│   └── style.css
│
├── ui.py
├── Agents.py
├── requirements.txt
├── .env.example
├── README.md
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/Psingla817/CitySphere-AI.git
cd CitySphere-AI
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install the dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
MISTRAL_API_KEY=your_mistral_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run ui.py
```





## 🎯 Key Concepts Demonstrated

- Agentic AI
- LangChain Agents
- Tool Calling
- Custom Tool Development
- LLM Reasoning
- Multi-tool Orchestration
- API Integration
- Prompt Engineering
- Streamlit Application Development

---

## 🔮 Future Enhancements

- Multi-city comparison
- Weather forecasting
- Interactive maps
- Voice-based interaction
- Additional domain-specific tools
- Memory-enabled conversations

---

