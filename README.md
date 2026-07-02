# 🏛️ FinAdvisor AI — Multi-Agent Financial Advisory System

A sophisticated financial advisory platform built with **LangGraph multi-agent architecture**, featuring specialized AI agents that work together for market analysis, portfolio management, and risk assessment.

## ✨ Key Features

- **Multi-Agent Architecture**: Supervisor orchestrator + 3 specialist agents + synthesizer
- **Parallel Execution**: All specialist agents run simultaneously via LangGraph's `Send` API
- **Advanced Prompting**: ReAct (Reasoning + Acting) for tool-using agents, Chain-of-Thought for orchestration
- **Real Market Data**: Live stock data via yfinance (no API key required)
- **Vector Knowledge Base**: ChromaDB stores financial knowledge and past analyses
- **Interactive Dashboard**: Premium Streamlit UI with chat, agent activity monitor, portfolio viz, risk dashboard

## 🏗️ Architecture

```
User → Streamlit Dashboard → Supervisor (CoT)
                                  ↓
              ┌──────────────────┼──────────────────┐
              ↓                  ↓                  ↓
       Market Analyst    Portfolio Manager    Risk Assessor
        (ReAct)           (ReAct)             (ReAct)
              ↓                  ↓                  ↓
              └──────────────────┼──────────────────┘
                                 ↓
                          Synthesizer (CoT)
                                 ↓
                      Final Advisory Report
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -e .
```

### 2. Set Up Environment
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 3. Seed Knowledge Base (Optional)
```bash
python main.py --seed
```

### 4. Run CLI
```bash
# Interactive mode
python main.py

# Single query
python main.py "Should I invest in AAPL stock for long-term growth?"
```

### 5. Run Dashboard
```bash
streamlit run dashboard/app.py
```

## 📁 Project Structure

```
├── src/
│   ├── config.py               # Global config, LLM setup
│   ├── agents/                 # Specialized AI agents
│   │   ├── supervisor.py       # CoT orchestrator
│   │   ├── market_analyst.py   # ReAct market analysis
│   │   ├── portfolio_manager.py # ReAct portfolio mgmt
│   │   ├── risk_assessor.py    # ReAct risk assessment
│   │   └── synthesizer.py     # CoT report synthesis
│   ├── tools/                  # LangChain tools
│   │   ├── market_data.py     # yfinance market data
│   │   ├── news_sentiment.py  # News & sentiment
│   │   ├── portfolio_calculator.py # Portfolio math
│   │   ├── risk_metrics.py    # Risk calculations
│   │   └── vector_search.py   # ChromaDB search
│   ├── graph/                  # LangGraph workflow
│   │   ├── state.py           # Shared state definition
│   │   ├── nodes.py           # Node wrappers
│   │   └── workflow.py        # Graph assembly
│   ├── storage/                # ChromaDB setup
│   │   ├── vectorstore.py     # Vector store operations
│   │   └── seed_data.py       # Knowledge base seeding
│   └── prompts/                # Advanced prompts
│       ├── supervisor_prompts.py
│       ├── market_prompts.py
│       ├── portfolio_prompts.py
│       ├── risk_prompts.py
│       └── synthesis_prompts.py
├── dashboard/                  # Streamlit UI
│   ├── app.py                 # Main dashboard
│   ├── components/            # UI components
│   └── styles/                # Custom CSS
├── docs/
│   └── dfd_and_workflows.md   # DFD & workflow documentation
└── tests/                     # Test suite
```

## 🧪 Testing

```bash
# Unit tests (no API key needed)
python -m pytest tests/test_tools.py -v

# Integration tests (requires OPENAI_API_KEY)
python -m pytest tests/test_workflow.py -v

# All tests
python -m pytest tests/ -v
```

## 📖 Documentation

See [docs/dfd_and_workflows.md](docs/dfd_and_workflows.md) for:
- Data Flow Diagrams (Level 0, 1, 2)
- Agent workflow state machines
- Parallel execution diagrams
- Prompting technique explanations

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Orchestration | LangGraph |
| Agent Framework | LangChain |
| LLM | OpenAI GPT-4o |
| Vector Store | ChromaDB |
| Dashboard | Streamlit |
| Charts | Plotly |
| Market Data | yfinance |
