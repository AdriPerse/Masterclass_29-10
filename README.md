# 🤖 AI Agents Masterclass - October 29, 2025

Welcome to the AI Agents Masterclass! This repository contains practical implementations of different types of AI agents, from simple reflex agents to advanced LangGraph-based conversational systems.

## 📚 Table of Contents

- [Overview](#overview)
- [Repository Structure](#repository-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Projects](#projects)
  - [1. Reflex Agent](#1-reflex-agent)
  - [2. Goal-Based Agent](#2-goal-based-agent)
  - [3. LangGraph](#3-langgraph)
- [Usage](#usage)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This masterclass explores the evolution of AI agents through three progressive implementations:

1. **Reflex Agent** - Simple condition-action rules
2. **Goal-Based Agent** - Agent that work towards specific objectives
3. **LangGraph Agents** - Advanced conversational agents with state management and RAG capabilities

📊 **[View Masterclass Slides](https://docs.google.com/presentation/d/1KwaIpHjz4CaGCWXZz9AzU3h63wl25oXDFCbk6ABzsx8/edit?usp=sharing)**

## 📁 Repository Structure

```
Masterclass_29-10/
├── 1_Reflex/
│   ├── environment.yml
│   └── reflex_agent.py
├── 2_Goal/
│   ├── environment.yml
│   └── goal.py
├── 3_LangGraph/
│   ├── environment.yml
│   ├── langgraph101.py
│   ├── AgenticRAG.ipynb
│   ├── RAG.ipynb
│   ├── super_agents.ipynb
│   └── langgraph_supervisor_hierarchy.ipynb
└── README.md
```

## ⚙️ Prerequisites

- **Anaconda** or **Miniconda** installed
- **Python** 3.10+
- **OpenAI API Key** (for LangGraph projects)
- Basic understanding of Python programming

## 🚀 Installation

Each project has its own isolated conda environment. Follow these steps to set up each project:

### General Setup

```bash
# Clone the repository
git clone https://github.com/AdriPerse/Masterclass_29-10.git
cd Masterclass_29-10
```

### For Each Project

Navigate to the project folder and create the environment:

```bash
# Example for Reflex Agent
cd 1_Reflex
conda env create -f environment.yml
conda activate reflex
```

Repeat for other projects with their respective environment names:
- `2_Goal`: `conda activate goal_based_agent`
- `3_LangGraph`: `conda activate langgraph101`

## 🎓 Projects

### 1. Reflex Agent

**Location:** `1_Reflex/`

A visual simulation of a security guard patrolling a 2x2 grid environment. The agent responds to intruders using simple condition-action rules.

#### Features:
- 🎮 Interactive matplotlib visualization
- 🚨 Automatic intruder detection and response
- 🔄 Continuous patrol mechanism
- ⌨️ Keyboard controls (SPACE to step, Q to quit)

#### Run:
```bash
cd 1_Reflex
conda activate reflex
python reflex_agent.py
```

#### How it works:
- Green zones = Secure
- Red zones = Intruder detected
- Blue circle = Security guard
- Agent patrols and alerts when detecting intruders

---

### 2. Goal-Based Agent

**Location:** `2_Goal/`

An intelligent appointment scheduling assistant that uses LangChain to collect user information and achieve a specific goal: booking a doctor's appointment.

#### Features:
- 🎯 Goal-oriented behavior (collect name, email, datetime)
- 🧠 Natural language understanding with GPT-4
- 🔍 Regex-based information extraction
- ✅ Automatic validation of date/time formats
- 💬 Conversational memory

#### Run:
```bash
cd 2_Goal
conda activate goal_based_agent

# Set your OpenAI API key
# Create a .env file with: OPENAI_API_KEY=your_key_here

python goal.py
```

#### Example Interaction:
```
You: Hi, my name is John Smith
Bot: ✅ Name saved. Still need: email, datetime
You: My email is john@example.com and I'd like to book for 2025-11-15 14:30
Bot: ✅ Email saved. ✅ Date and time saved.
Bot: ✅ Your appointment is confirmed!
```

---

### 3. LangGraph

**Location:** `3_LangGraph/`

Advanced implementations using LangGraph for building stateful, multi-agent systems with conversation management, RAG, and supervisor hierarchies.

#### Projects Included:

##### 📝 langgraph101.py
A simple chatbot demonstrating basic LangGraph concepts with state management.

```bash
cd 3_LangGraph
conda activate langgraph101
python langgraph101.py
```

##### 📓 Jupyter Notebooks

1. **AgenticRAG.ipynb** - Retrieval-Augmented Generation with agentic workflows
2. **RAG.ipynb** - Traditional RAG implementation
3. **super_agents.ipynb** - Multi-agent collaboration examples
4. **langgraph_supervisor_hierarchy.ipynb** - Hierarchical agent supervision patterns

Run notebooks:
```bash
cd 3_LangGraph
conda activate langgraph101
jupyter notebook
```

#### Features:
- 🔄 State management with typed dictionaries
- 💾 Conversation history tracking
- 🤖 Multi-agent orchestration
- 🔍 RAG for knowledge-enhanced responses
- 🎛️ Supervisor patterns for complex workflows
- 🌐 Integration with OpenAI, Tavily, Wikipedia

---

## 💡 Usage

### Environment Variables

For projects 2 and 3, create a `.env` file in the project directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here  # Optional, for LangGraph
```

### API Keys

- **OpenAI**: Get your key from [OpenAI Platform](https://platform.openai.com/api-keys)
- **Tavily**: Get your key from [Tavily](https://tavily.com/) (optional, for web search features)
- **Google AI** (Alternative): Get from [Google AI Studio](https://ai.google.dev/gemini-api/docs/api-key)

## 🛠️ Technologies Used

- **Python** 3.10+
- **LangChain** - Agent framework and LLM integration
- **LangGraph** - State management and multi-agent workflows
- **OpenAI GPT-4** - Language model
- **Matplotlib** - Visualization for reflex agent
- **Jupyter** - Interactive notebooks
- **Chroma** - Vector database for RAG
- **Python-dotenv** - Environment variable management

## 📖 Learning Path

1. **Start with Reflex Agent** - Understand basic agent architecture
2. **Move to Goal-Based Agent** - Learn about goal-oriented behavior and LLMs
3. **Explore LangGraph** - Master advanced state management and multi-agent systems
4. **Experiment with Notebooks** - Deep dive into RAG and supervisor patterns

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new agent implementations
- Improve documentation
- Add new examples

## 📄 License

This project is for educational purposes as part of the AI Agents Masterclass.

## 🙏 Acknowledgments

- LangChain and LangGraph communities
- OpenAI for GPT models
- All masterclass participants

---

**Happy Learning!** 🚀

For questions or issues, please open an issue in the repository.
