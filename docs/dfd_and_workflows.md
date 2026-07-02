# 📊 Financial Advisory Multi-Agent System — DFD & Workflows

> **Comprehensive documentation of Data Flow Diagrams, Agent Workflows, Communication Protocols, and System Architecture for the Financial Advisory Multi-Agent System.**

---

## Table of Contents

1. [System Overview](#1-system-overview)
2. [Data Flow Diagrams](#2-data-flow-diagrams)
3. [Agent Workflow Diagrams](#3-agent-workflow-diagrams)
4. [LangGraph State Machine](#4-langgraph-state-machine)
5. [Parallel Execution Flow](#5-parallel-execution-flow)
6. [Agent Communication Protocol](#6-agent-communication-protocol)
7. [Prompting Techniques](#7-prompting-techniques)
8. [Data Storage Architecture](#8-data-storage-architecture)
9. [Dashboard Architecture](#9-dashboard-architecture)

---

## 1. System Overview

The **Financial Advisory Multi-Agent System** is an AI-powered advisory platform that orchestrates multiple specialized agents to deliver comprehensive financial guidance. A central Supervisor agent decomposes user queries, dispatches work to specialist agents executing in parallel, and a Synthesizer agent consolidates their findings into a unified advisory report.

> [!NOTE]
> All agents operate within a LangGraph StateGraph, communicating through a shared `AdvisoryState` with Annotated reducers that guarantee safe concurrent writes during parallel execution.

### Tech Stack

| Layer              | Technology                  | Purpose                                      |
| ------------------ | --------------------------- | -------------------------------------------- |
| Orchestration      | **LangGraph**               | State machine, parallel fan-out/fan-in       |
| LLM Framework      | **LangChain**               | Agent construction, tool binding, prompting  |
| Language Model     | **OpenAI GPT-4o**           | Reasoning engine for all agents              |
| Vector Store       | **ChromaDB**                | Persistent knowledge & analysis storage      |
| Embeddings         | **OpenAI text-embedding**   | Document vectorization for retrieval         |
| Dashboard          | **Streamlit**               | Interactive UI, chat, visualizations         |
| Visualization      | **Plotly**                  | Portfolio & risk charts                      |
| Data Validation    | **Pydantic**                | State schemas, message validation            |
| Runtime            | **Python 3.11+**            | Core runtime environment                    |

### Agent Summary

| Agent               | Pattern             | Role                                         |
| -------------------- | ------------------- | -------------------------------------------- |
| Supervisor           | Chain-of-Thought    | Query analysis, agent routing, orchestration |
| Market Analyst       | ReAct               | Market data retrieval & analysis             |
| Portfolio Manager    | ReAct               | Portfolio optimization & metrics             |
| Risk Assessor        | ReAct               | Risk quantification & stress testing         |
| Synthesizer          | Chain-of-Thought    | Cross-agent result synthesis & reporting     |

---

## 2. Data Flow Diagrams

### 2.1 Level 0 — Context Diagram

The highest-level view shows the system as a single process interacting with external entities.

```mermaid
flowchart LR
    User["👤 User"]
    System["🏛️ Financial Advisory\nMulti-Agent System"]
    ExtData["🌐 External\nFinancial Data"]
    VectorStore[("🗄️ ChromaDB\nVector Store")]

    User -- "Financial queries\nPortfolio data" --> System
    System -- "Advisory reports\nVisualizations" --> User
    System -- "API requests\n(prices, news, indices)" --> ExtData
    ExtData -- "Market data\nSentiment scores" --> System
    System -- "Store analyses\nEmbeddings" --> VectorStore
    VectorStore -- "Retrieved context\nHistorical analyses" --> System

    style User fill:#E8E8E8,stroke:#555,stroke-width:2px,color:#000
    style System fill:#4A90D9,stroke:#2C5F8A,stroke-width:3px,color:#fff
    style ExtData fill:#3498DB,stroke:#2471A3,stroke-width:2px,color:#fff
    style VectorStore fill:#2ECC71,stroke:#1E8449,stroke-width:2px,color:#fff
```

### 2.2 Level 1 — System Diagram

Expanding the system process reveals the internal agent pipeline and data stores.

```mermaid
flowchart TB
    User["👤 User"]
    Dashboard["📊 Streamlit Dashboard"]
    Supervisor["🧠 Supervisor Agent\n(Chain-of-Thought)"]
    MA["📈 Market Analyst\n(ReAct)"]
    PM["💼 Portfolio Manager\n(ReAct)"]
    RA["⚠️ Risk Assessor\n(ReAct)"]
    Synth["🔮 Synthesizer\n(Chain-of-Thought)"]
    ChromaDB[("🗄️ ChromaDB")]
    Tools["🔧 External Tools\n& APIs"]

    User -- "Query / Portfolio" --> Dashboard
    Dashboard -- "Invoke workflow" --> Supervisor
    Supervisor -- "Send API\n(parallel dispatch)" --> MA & PM & RA
    MA -- "Market analysis" --> Synth
    PM -- "Portfolio analysis" --> Synth
    RA -- "Risk assessment" --> Synth
    Synth -- "Unified report" --> Dashboard
    Dashboard -- "Report &\nvisualizations" --> User

    MA <-. "Store / Retrieve" .-> ChromaDB
    PM <-. "Store / Retrieve" .-> ChromaDB
    RA <-. "Store / Retrieve" .-> ChromaDB

    MA <-- "API calls" --> Tools
    PM <-- "Calculations" --> Tools
    RA <-- "Risk models" --> Tools

    style User fill:#E8E8E8,stroke:#555,stroke-width:2px,color:#000
    style Dashboard fill:#E8E8E8,stroke:#555,stroke-width:2px,color:#000
    style Supervisor fill:#4A90D9,stroke:#2C5F8A,stroke-width:2px,color:#fff
    style MA fill:#50C878,stroke:#2E7D4F,stroke-width:2px,color:#fff
    style PM fill:#FFB347,stroke:#CC8A30,stroke-width:2px,color:#000
    style RA fill:#FF6B6B,stroke:#CC4444,stroke-width:2px,color:#fff
    style Synth fill:#9B59B6,stroke:#7D3C98,stroke-width:2px,color:#fff
    style ChromaDB fill:#2ECC71,stroke:#1E8449,stroke-width:2px,color:#fff
    style Tools fill:#3498DB,stroke:#2471A3,stroke-width:2px,color:#fff
```

### 2.3 Level 2 — Agent Detail Diagrams

#### Market Analyst Agent (ReAct)

```mermaid
flowchart TB
    Input["📥 Received Query\n+ Market Context"]
    Think["💭 Thought\nIdentify needed data"]
    Act["⚡ Action\nInvoke Tool"]
    Observe["👁️ Observation\nProcess Result"]
    Conclude["✅ Conclusion\nMarket Analysis"]

    T1["🔧 get_stock_price"]
    T2["🔧 get_sector_performance"]
    T3["🔧 get_market_indices"]
    T4["🔧 get_historical_prices"]
    T5["🔧 get_market_news"]
    T6["🔧 analyze_sentiment"]
    T7["🔧 search_financial_knowledge"]

    Input --> Think
    Think --> Act
    Act --> Observe
    Observe -->|"Need more data"| Think
    Observe -->|"Sufficient"| Conclude

    Act --- T1 & T2 & T3 & T4 & T5 & T6 & T7

    style Input fill:#50C878,stroke:#2E7D4F,stroke-width:2px,color:#fff
    style Think fill:#50C878,stroke:#2E7D4F,stroke-width:1px,color:#fff
    style Act fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style Observe fill:#50C878,stroke:#2E7D4F,stroke-width:1px,color:#fff
    style Conclude fill:#50C878,stroke:#2E7D4F,stroke-width:2px,color:#fff
    style T1 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T2 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T3 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T4 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T5 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T6 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T7 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
```

#### Portfolio Manager Agent (ReAct)

```mermaid
flowchart TB
    Input["📥 Received Query\n+ Portfolio Data"]
    Think["💭 Thought\nAnalyze portfolio needs"]
    Act["⚡ Action\nInvoke Tool"]
    Observe["👁️ Observation\nProcess Result"]
    Conclude["✅ Conclusion\nPortfolio Recommendations"]

    T1["🔧 calculate_portfolio_return"]
    T2["🔧 calculate_sharpe_ratio"]
    T3["🔧 optimize_allocation"]
    T4["🔧 calculate_portfolio_metrics"]
    T5["🔧 search_financial_knowledge"]

    Input --> Think
    Think --> Act
    Act --> Observe
    Observe -->|"Need more analysis"| Think
    Observe -->|"Sufficient"| Conclude

    Act --- T1 & T2 & T3 & T4 & T5

    style Input fill:#FFB347,stroke:#CC8A30,stroke-width:2px,color:#000
    style Think fill:#FFB347,stroke:#CC8A30,stroke-width:1px,color:#000
    style Act fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style Observe fill:#FFB347,stroke:#CC8A30,stroke-width:1px,color:#000
    style Conclude fill:#FFB347,stroke:#CC8A30,stroke-width:2px,color:#000
    style T1 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T2 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T3 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T4 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T5 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
```

#### Risk Assessor Agent (ReAct)

```mermaid
flowchart TB
    Input["📥 Received Query\n+ Risk Parameters"]
    Think["💭 Thought\nIdentify risk dimensions"]
    Act["⚡ Action\nInvoke Tool"]
    Observe["👁️ Observation\nProcess Result"]
    Conclude["✅ Conclusion\nRisk Assessment"]

    T1["🔧 calculate_var"]
    T2["🔧 calculate_max_drawdown"]
    T3["🔧 stress_test"]
    T4["🔧 calculate_beta"]
    T5["🔧 calculate_correlation_matrix"]
    T6["🔧 search_financial_knowledge"]

    Input --> Think
    Think --> Act
    Act --> Observe
    Observe -->|"Need more metrics"| Think
    Observe -->|"Sufficient"| Conclude

    Act --- T1 & T2 & T3 & T4 & T5 & T6

    style Input fill:#FF6B6B,stroke:#CC4444,stroke-width:2px,color:#fff
    style Think fill:#FF6B6B,stroke:#CC4444,stroke-width:1px,color:#fff
    style Act fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style Observe fill:#FF6B6B,stroke:#CC4444,stroke-width:1px,color:#fff
    style Conclude fill:#FF6B6B,stroke:#CC4444,stroke-width:2px,color:#fff
    style T1 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T2 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T3 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T4 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T5 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style T6 fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
```

---

## 3. Agent Workflow Diagrams

### 3.1 Supervisor Workflow (Chain-of-Thought)

The Supervisor uses structured Chain-of-Thought reasoning to decompose the user query and orchestrate specialist agents.

```mermaid
stateDiagram-v2
    [*] --> ParseQuery
    ParseQuery --> IdentifyTopics
    IdentifyTopics --> DetermineAgents
    DetermineAgents --> PlanDispatch
    PlanDispatch --> DispatchAgents
    DispatchAgents --> MonitorExecution
    MonitorExecution --> ValidateResults
    ValidateResults --> ReturnToSynthesizer

    ParseQuery: 📝 Parse Query
    IdentifyTopics: 🔍 Identify Topics
    DetermineAgents: 🎯 Determine Agents
    PlanDispatch: 📋 Plan Dispatch
    DispatchAgents: 🚀 Dispatch via Send API
    MonitorExecution: 📡 Monitor Execution
    ValidateResults: ✅ Validate Results
    ReturnToSynthesizer: 📤 Forward to Synthesizer
```

**Step-by-step breakdown:**

| Step                 | Description                                                                 |
| -------------------- | --------------------------------------------------------------------------- |
| **Parse Query**      | Extract intent, entities, and constraints from the user's natural language query |
| **Identify Topics**  | Classify which financial domains are relevant (market, portfolio, risk)     |
| **Determine Agents** | Select which specialist agents need to be activated                         |
| **Plan Dispatch**    | Construct `Send` commands with per-agent context and parameters             |
| **Dispatch Agents**  | Execute parallel fan-out via LangGraph's `Send` API                        |
| **Monitor Execution**| Track agent progress through shared state updates                          |
| **Validate Results** | Ensure all dispatched agents returned valid outputs                        |
| **Forward**          | Pass aggregated results to Synthesizer                                     |

### 3.2 ReAct Agent Workflow (Generic)

All three specialist agents — Market Analyst, Portfolio Manager, and Risk Assessor — follow the same ReAct (Reasoning + Acting) loop.

```mermaid
stateDiagram-v2
    [*] --> ReceiveTask
    ReceiveTask --> Thought
    Thought --> Action
    Action --> Observation
    Observation --> EvaluateSufficiency

    EvaluateSufficiency --> Thought: Insufficient data
    EvaluateSufficiency --> Conclusion: Sufficient data

    Conclusion --> StoreInChromaDB
    StoreInChromaDB --> WriteToState
    WriteToState --> [*]

    ReceiveTask: 📥 Receive Task from Supervisor
    Thought: 💭 Thought — Reason about next step
    Action: ⚡ Action — Invoke tool
    Observation: 👁️ Observation — Process tool output
    EvaluateSufficiency: 🔄 Evaluate Sufficiency
    Conclusion: ✅ Generate Conclusion
    StoreInChromaDB: 🗄️ Store in ChromaDB
    WriteToState: 📤 Write to Shared State
```

> [!IMPORTANT]
> Each ReAct iteration is bounded by a configurable maximum step limit (default: 5) to prevent infinite loops. If the limit is reached, the agent produces a best-effort conclusion from collected observations.

### 3.3 Synthesizer Workflow (Chain-of-Thought)

The Synthesizer applies structured reasoning to merge all agent outputs into a coherent advisory report.

```mermaid
stateDiagram-v2
    [*] --> CollectResults
    CollectResults --> ReviewMarket
    ReviewMarket --> ReviewPortfolio
    ReviewPortfolio --> ReviewRisk
    ReviewRisk --> CrossReference
    CrossReference --> IdentifyConflicts
    IdentifyConflicts --> ResolveConflicts
    ResolveConflicts --> GenerateReport
    GenerateReport --> FormatOutput
    FormatOutput --> [*]

    CollectResults: 📥 Collect All Agent Results
    ReviewMarket: 📈 Review Market Analysis
    ReviewPortfolio: 💼 Review Portfolio Analysis
    ReviewRisk: ⚠️ Review Risk Assessment
    CrossReference: 🔗 Cross-Reference Findings
    IdentifyConflicts: ❓ Identify Conflicts
    ResolveConflicts: ⚖️ Resolve Conflicts
    GenerateReport: 📝 Generate Unified Report
    FormatOutput: 🎨 Format for Dashboard
```

**Synthesis phases:**

| Phase                  | Action                                                                    |
| ---------------------- | ------------------------------------------------------------------------- |
| **Review Market**      | Parse market analyst output for trends, sentiment, sector performance     |
| **Review Portfolio**   | Parse portfolio metrics, allocations, optimization suggestions            |
| **Review Risk**        | Parse VaR, drawdown, stress test results, correlation matrices            |
| **Cross-Reference**    | Align market outlook with portfolio positioning and risk exposure          |
| **Identify Conflicts** | Detect contradictions (e.g., bullish market view vs. high risk indicators) |
| **Resolve Conflicts**  | Apply weighted reasoning to produce balanced recommendations              |
| **Generate Report**    | Produce structured advisory with sections and confidence levels           |

---

## 4. LangGraph State Machine

The full `StateGraph` defines the orchestration topology — including the parallel fan-out to specialist agents and fan-in at the synthesizer.

```mermaid
flowchart TB
    START(("▶ START"))
    supervisor["🧠 Supervisor\n(Chain-of-Thought)"]
    route{"🔀 Route\n(Conditional Edge)"}
    market["📈 Market\nAnalyst"]
    portfolio["💼 Portfolio\nManager"]
    risk["⚠️ Risk\nAssessor"]
    synthesizer["🔮 Synthesizer\n(Chain-of-Thought)"]
    END(("⏹ END"))

    START --> supervisor
    supervisor --> route

    route -->|"Send(market_analyst)"| market
    route -->|"Send(portfolio_manager)"| portfolio
    route -->|"Send(risk_assessor)"| risk

    market --> synthesizer
    portfolio --> synthesizer
    risk --> synthesizer

    synthesizer --> END

    style START fill:#888,stroke:#555,stroke-width:2px,color:#fff
    style END fill:#888,stroke:#555,stroke-width:2px,color:#fff
    style supervisor fill:#4A90D9,stroke:#2C5F8A,stroke-width:2px,color:#fff
    style route fill:#F0E68C,stroke:#BDB76B,stroke-width:2px,color:#000
    style market fill:#50C878,stroke:#2E7D4F,stroke-width:2px,color:#fff
    style portfolio fill:#FFB347,stroke:#CC8A30,stroke-width:2px,color:#000
    style risk fill:#FF6B6B,stroke:#CC4444,stroke-width:2px,color:#fff
    style synthesizer fill:#9B59B6,stroke:#7D3C98,stroke-width:2px,color:#fff
```

### State Schema: `AdvisoryState`

```python
class AdvisoryState(TypedDict):
    # User input
    user_query: str
    portfolio_data: Optional[dict]

    # Supervisor planning
    dispatch_plan: list[str]           # which agents to activate
    agent_instructions: dict           # per-agent context

    # Agent outputs (Annotated reducers for parallel safety)
    market_analysis: Annotated[str, reducer_append]
    portfolio_analysis: Annotated[str, reducer_append]
    risk_assessment: Annotated[str, reducer_append]

    # Communication channels
    agent_messages: Annotated[list[dict], operator.add]
    agent_trace: Annotated[list[dict], operator.add]

    # Final output
    synthesized_report: str
    confidence_scores: dict
```

> [!TIP]
> The `Annotated` type with custom reducers (`operator.add`, `reducer_append`) enables multiple agents writing to the same state field concurrently without data loss. LangGraph merges writes automatically during the fan-in step.

---

## 5. Parallel Execution Flow

### 5.1 Sequence Diagram — Send API Dispatch

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant D as 📊 Dashboard
    participant S as 🧠 Supervisor
    participant MA as 📈 Market Analyst
    participant PM as 💼 Portfolio Manager
    participant RA as ⚠️ Risk Assessor
    participant SY as 🔮 Synthesizer

    U->>D: Submit query + portfolio
    D->>S: Invoke StateGraph
    
    Note over S: Chain-of-Thought reasoning
    S->>S: Parse query, identify topics
    S->>S: Determine agents: [MA, PM, RA]
    
    par Parallel Fan-Out via Send API
        S->>MA: Send("market_analyst", context)
        S->>PM: Send("portfolio_manager", context)
        S->>RA: Send("risk_assessor", context)
    end

    par Parallel Agent Execution
        Note over MA: ReAct loop (2-5 iterations)
        MA->>MA: Thought → Action → Observe
        MA-->>SY: market_analysis result

        Note over PM: ReAct loop (2-5 iterations)
        PM->>PM: Thought → Action → Observe
        PM-->>SY: portfolio_analysis result

        Note over RA: ReAct loop (2-5 iterations)
        RA->>RA: Thought → Action → Observe
        RA-->>SY: risk_assessment result
    end

    Note over SY: Fan-in — all results collected
    SY->>SY: Cross-reference & synthesize
    SY->>D: Unified advisory report
    D->>U: Render report + visualizations
```

### 5.2 Timeline — Parallel vs Sequential Latency

```mermaid
gantt
    title Execution Timeline — Parallel vs Sequential
    dateFormat X
    axisFormat %s sec

    section Sequential (Baseline)
    Supervisor CoT         :s1, 0, 2
    Market Analyst ReAct   :s2, after s1, 8
    Portfolio Manager ReAct:s3, after s2, 6
    Risk Assessor ReAct    :s4, after s3, 7
    Synthesizer CoT        :s5, after s4, 3

    section Parallel (Optimized)
    Supervisor CoT         :p1, 0, 2
    Market Analyst ReAct   :p2, after p1, 8
    Portfolio Manager ReAct:p3, after p1, 6
    Risk Assessor ReAct    :p4, after p1, 7
    Synthesizer CoT        :p5, after p2, 3
```

> [!NOTE]
> **Sequential total: ~26 seconds** vs **Parallel total: ~13 seconds**. Parallel execution via the `Send` API reduces end-to-end latency by approximately **50%** for typical three-agent queries.

---

## 6. Agent Communication Protocol

### 6.1 Communication via Shared State

Agents do **not** communicate directly with each other. Instead, all communication flows through the shared `AdvisoryState` object managed by LangGraph. This ensures thread safety and deterministic execution.

```mermaid
flowchart LR
    MA["📈 Market Analyst"]
    PM["💼 Portfolio Manager"]
    RA["⚠️ Risk Assessor"]
    State[("📦 AdvisoryState\n(Shared State)")]
    SY["🔮 Synthesizer"]

    MA -- "Write:\nagent_messages\nmarket_analysis\nagent_trace" --> State
    PM -- "Write:\nagent_messages\nportfolio_analysis\nagent_trace" --> State
    RA -- "Write:\nagent_messages\nrisk_assessment\nagent_trace" --> State
    State -- "Read:\nall fields" --> SY

    style MA fill:#50C878,stroke:#2E7D4F,stroke-width:2px,color:#fff
    style PM fill:#FFB347,stroke:#CC8A30,stroke-width:2px,color:#000
    style RA fill:#FF6B6B,stroke:#CC4444,stroke-width:2px,color:#fff
    style State fill:#F0E68C,stroke:#BDB76B,stroke-width:3px,color:#000
    style SY fill:#9B59B6,stroke:#7D3C98,stroke-width:2px,color:#fff
```

### 6.2 Message Format

Every agent writes structured messages to the `agent_messages` list:

```json
{
  "agent_id": "market_analyst",
  "timestamp": "2026-07-02T15:32:28Z",
  "message_type": "analysis_result",
  "status": "completed",
  "confidence": 0.87,
  "content": {
    "summary": "Bullish outlook for tech sector based on...",
    "key_findings": ["AAPL up 3.2%", "Sector rotation detected"],
    "tools_used": ["get_stock_price", "get_sector_performance"],
    "iterations": 3
  }
}
```

**Supported message types:**

| Type                | Description                              | Written By            |
| ------------------- | ---------------------------------------- | --------------------- |
| `task_received`     | Acknowledges receipt of dispatched task   | All specialist agents |
| `tool_invocation`   | Records each tool call in the ReAct loop | All specialist agents |
| `observation`       | Records tool output and interpretation   | All specialist agents |
| `analysis_result`   | Final analysis from a specialist agent   | All specialist agents |
| `synthesis_result`  | Unified advisory report                  | Synthesizer           |
| `dispatch_plan`     | Routing plan for the query               | Supervisor            |

### 6.3 Trace Format

The `agent_trace` list records granular execution steps for observability:

```json
{
  "agent_id": "portfolio_manager",
  "step": 2,
  "type": "action",
  "tool": "optimize_allocation",
  "input": {"tickers": ["AAPL", "GOOGL", "MSFT"], "target": "max_sharpe"},
  "output_summary": "Optimal weights: AAPL=40%, GOOGL=35%, MSFT=25%",
  "duration_ms": 450,
  "timestamp": "2026-07-02T15:32:30Z"
}
```

### 6.4 Example Message Flow — Sample Query

**User Query:** *"Analyze my tech-heavy portfolio's risk exposure given current market conditions"*

```mermaid
sequenceDiagram
    participant S as 🧠 Supervisor
    participant State as 📦 AdvisoryState
    participant MA as 📈 Market Analyst
    participant PM as 💼 Portfolio Manager
    participant RA as ⚠️ Risk Assessor
    participant SY as 🔮 Synthesizer

    Note over S: CoT: "Query involves market conditions → MA,<br/>portfolio analysis → PM, risk exposure → RA"
    S->>State: dispatch_plan = [MA, PM, RA]
    S->>State: agent_instructions = {per-agent context}

    par Agent Execution
        MA->>State: {type: task_received, agent: MA}
        MA->>State: {type: tool_invocation, tool: get_sector_performance}
        MA->>State: {type: tool_invocation, tool: get_market_news}
        MA->>State: {type: tool_invocation, tool: analyze_sentiment}
        MA->>State: {type: analysis_result, content: "Tech sector bullish..."}

        PM->>State: {type: task_received, agent: PM}
        PM->>State: {type: tool_invocation, tool: calculate_portfolio_metrics}
        PM->>State: {type: tool_invocation, tool: optimize_allocation}
        PM->>State: {type: analysis_result, content: "Portfolio overweight tech..."}

        RA->>State: {type: task_received, agent: RA}
        RA->>State: {type: tool_invocation, tool: calculate_var}
        RA->>State: {type: tool_invocation, tool: calculate_beta}
        RA->>State: {type: tool_invocation, tool: stress_test}
        RA->>State: {type: analysis_result, content: "VaR 95% = -4.2%..."}
    end

    SY->>State: Read all agent results
    Note over SY: CoT Synthesis
    SY->>State: {type: synthesis_result, content: "Unified report..."}
```

---

## 7. Prompting Techniques

### 7.1 Chain-of-Thought (CoT)

> Used by the **Supervisor** and **Synthesizer** agents for structured, transparent reasoning.

Chain-of-Thought prompting instructs the LLM to break complex problems into sequential reasoning steps before producing a final answer. This improves accuracy on multi-step tasks and provides full observability into the decision-making process.

**Supervisor CoT Example:**

```
User Query: "Should I rebalance my portfolio given the current market downturn?"

Step 1 — Parse Intent: The user wants rebalancing advice considering market conditions.
Step 2 — Identify Domains:
  • Market conditions → Market Analyst needed
  • Portfolio rebalancing → Portfolio Manager needed
  • Downside risk assessment → Risk Assessor needed
Step 3 — All three agents are required.
Step 4 — Construct dispatch plan:
  • Market Analyst: Analyze current downturn severity, sector impact
  • Portfolio Manager: Evaluate current allocation, suggest rebalancing
  • Risk Assessor: Calculate downside risk, stress test rebalanced portfolio

Decision: Dispatch [Market Analyst, Portfolio Manager, Risk Assessor] in parallel.
```

**Synthesizer CoT Example:**

```
Step 1 — Review Market Analysis:
  Market is in a correction (-8% from peak). Tech hardest hit (-12%).
  Sentiment: bearish short-term, neutral medium-term.

Step 2 — Review Portfolio Analysis:
  Current allocation: 60% tech, 25% healthcare, 15% bonds.
  Recommended: 45% tech, 25% healthcare, 20% bonds, 10% commodities.
  Expected Sharpe improvement: 0.72 → 0.89.

Step 3 — Review Risk Assessment:
  Current VaR (95%): -6.1%. Post-rebalance VaR (95%): -4.3%.
  Max drawdown reduction: 18% → 12%.
  Beta: 1.4 → 1.1.

Step 4 — Cross-Reference:
  Market downturn supports reducing tech exposure (aligns with PM recommendation).
  Risk metrics confirm significant improvement from rebalancing.
  No conflicts between agent recommendations.

Step 5 — Final Advisory:
  RECOMMENDATION: Rebalance portfolio. Reduce tech from 60% to 45%,
  add 10% commodities as hedge. Expected risk reduction: 30%.
  Confidence: HIGH (all agents aligned).
```

### 7.2 ReAct (Reasoning + Acting)

> Used by the **Market Analyst**, **Portfolio Manager**, and **Risk Assessor** agents for tool-augmented reasoning.

ReAct interleaves reasoning (Thought) with tool use (Action) and result processing (Observation), allowing the agent to dynamically adapt its strategy based on real-time data.

**Market Analyst ReAct Example:**

```
Thought 1: I need to assess the current market downturn. Let me start by checking
           major indices.

Action 1: get_market_indices()
Observation 1: S&P 500: 4,280 (-2.1%), NASDAQ: 13,150 (-3.4%), DOW: 33,800 (-1.2%)

Thought 2: NASDAQ is hit hardest, suggesting tech-heavy selling. Let me check
           tech sector specifically.

Action 2: get_sector_performance(sector="technology")
Observation 2: Technology sector: -12.3% (30-day), -3.4% (1-day).
               Top losers: NVDA (-5.2%), META (-4.1%)

Thought 3: Significant tech correction. Let me check market sentiment via news.

Action 3: get_market_news(topic="tech sector downturn")
Observation 3: [3 articles found] — Fed rate concerns, AI valuation fears,
               earnings season uncertainty.

Action 4: analyze_sentiment(texts=[...articles...])
Observation 4: Overall sentiment: -0.62 (bearish). Key themes: rates, overvaluation.

Conclusion: The market is experiencing a tech-led correction driven by rate fears
            and valuation concerns. NASDAQ down 3.4% with tech sector -12.3% monthly.
            Sentiment strongly bearish. Recommend caution on tech-heavy positions.
```

### 7.3 CoT vs ReAct — Visual Comparison

```mermaid
flowchart LR
    subgraph CoT["Chain-of-Thought (Supervisor & Synthesizer)"]
        direction TB
        C1["Step 1: Analyze"] --> C2["Step 2: Reason"]
        C2 --> C3["Step 3: Evaluate"]
        C3 --> C4["Step 4: Conclude"]
    end

    subgraph ReAct["ReAct (Specialist Agents)"]
        direction TB
        R1["💭 Thought"] --> R2["⚡ Action (Tool)"]
        R2 --> R3["👁️ Observation"]
        R3 -->|"Loop"| R1
        R3 -->|"Done"| R4["✅ Conclusion"]
    end

    style CoT fill:#4A90D9,stroke:#2C5F8A,stroke-width:2px,color:#fff
    style ReAct fill:#50C878,stroke:#2E7D4F,stroke-width:2px,color:#fff
    style C1 fill:#5BA0E9,stroke:#4A90D9,color:#fff
    style C2 fill:#5BA0E9,stroke:#4A90D9,color:#fff
    style C3 fill:#5BA0E9,stroke:#4A90D9,color:#fff
    style C4 fill:#5BA0E9,stroke:#4A90D9,color:#fff
    style R1 fill:#60D888,stroke:#50C878,color:#fff
    style R2 fill:#3498DB,stroke:#2471A3,color:#fff
    style R3 fill:#60D888,stroke:#50C878,color:#fff
    style R4 fill:#60D888,stroke:#50C878,color:#fff
```

| Aspect              | Chain-of-Thought (CoT)                | ReAct                                   |
| ------------------- | ------------------------------------- | --------------------------------------- |
| **Used By**         | Supervisor, Synthesizer               | Market Analyst, Portfolio Mgr, Risk     |
| **External Tools**  | None — pure reasoning                 | Yes — invokes tools dynamically         |
| **Loop Structure**  | Linear steps                          | Iterative Thought → Action → Observe    |
| **Best For**        | Planning, synthesis, decision-making  | Data gathering, computation, analysis   |
| **Observability**   | Step-by-step reasoning trace          | Full tool invocation & result log       |

---

## 8. Data Storage Architecture

### 8.1 ChromaDB Collections

| Collection              | Purpose                                           | Stored By          | Queried By            |
| ----------------------- | ------------------------------------------------- | ------------------ | --------------------- |
| `financial_knowledge`   | General financial concepts, strategies, best practices | System (pre-loaded)| All agents            |
| `market_analyses`       | Historical market analyses and reports             | Market Analyst     | Market Analyst, Synthesizer |
| `portfolio_analyses`    | Past portfolio optimizations and recommendations   | Portfolio Manager  | Portfolio Manager, Synthesizer |
| `risk_analyses`         | Historical risk assessments and stress test results | Risk Assessor      | Risk Assessor, Synthesizer |

### 8.2 Embedding Pipeline

```mermaid
flowchart LR
    Source["📄 Source Document\n(Analysis / Report)"]
    Chunk["✂️ Text Chunking\n(512 tokens, 50 overlap)"]
    Embed["🔢 Embedding Model\n(OpenAI text-embedding)"]
    Store["🗄️ ChromaDB\nCollection"]

    Source --> Chunk --> Embed --> Store

    Meta["📋 Metadata\n- agent_id\n- timestamp\n- query_context\n- confidence"]
    Meta -.-> Store

    style Source fill:#E8E8E8,stroke:#555,stroke-width:1px,color:#000
    style Chunk fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style Embed fill:#9B59B6,stroke:#7D3C98,stroke-width:1px,color:#fff
    style Store fill:#2ECC71,stroke:#1E8449,stroke-width:2px,color:#fff
    style Meta fill:#F0E68C,stroke:#BDB76B,stroke-width:1px,color:#000
```

### 8.3 Store & Retrieve Data Flows

#### Store Operation (Post-Analysis)

```mermaid
flowchart TB
    Agent["🤖 Specialist Agent"]
    Format["📝 Format Analysis\nas Document"]
    AddMeta["🏷️ Attach Metadata\n(agent_id, timestamp, context)"]
    Embed["🔢 Generate Embedding"]
    Upsert["💾 Upsert to ChromaDB\nCollection"]

    Agent --> Format --> AddMeta --> Embed --> Upsert

    style Agent fill:#50C878,stroke:#2E7D4F,stroke-width:2px,color:#fff
    style Format fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style AddMeta fill:#FFB347,stroke:#CC8A30,stroke-width:1px,color:#000
    style Embed fill:#9B59B6,stroke:#7D3C98,stroke-width:1px,color:#fff
    style Upsert fill:#2ECC71,stroke:#1E8449,stroke-width:2px,color:#fff
```

#### Retrieve Operation (Pre-Analysis)

```mermaid
flowchart TB
    Agent["🤖 Specialist Agent"]
    Query["🔍 Formulate Query\nfrom Task Context"]
    Embed["🔢 Embed Query"]
    Search["🔎 Similarity Search\n(top-k = 3)"]
    Filter["🏷️ Filter by Metadata\n(recency, relevance)"]
    Inject["💉 Inject into\nAgent Context"]

    Agent --> Query --> Embed --> Search --> Filter --> Inject

    style Agent fill:#50C878,stroke:#2E7D4F,stroke-width:2px,color:#fff
    style Query fill:#3498DB,stroke:#2471A3,stroke-width:1px,color:#fff
    style Embed fill:#9B59B6,stroke:#7D3C98,stroke-width:1px,color:#fff
    style Search fill:#2ECC71,stroke:#1E8449,stroke-width:1px,color:#fff
    style Filter fill:#FFB347,stroke:#CC8A30,stroke-width:1px,color:#000
    style Inject fill:#FF6B6B,stroke:#CC4444,stroke-width:1px,color:#fff
```

> [!TIP]
> The `search_financial_knowledge` tool available to all agents wraps the retrieve operation, automatically handling embedding, similarity search, and metadata filtering. Agents invoke it as a standard ReAct tool.

---

## 9. Dashboard Architecture

### 9.1 Component Hierarchy

```mermaid
flowchart TB
    App["🏠 Streamlit App\n(app.py)"]

    Sidebar["📋 Sidebar\n- Navigation\n- Portfolio Input\n- Settings"]
    ChatView["💬 Chat Interface\n- Message History\n- Query Input"]
    AgentMonitor["🔍 Agent Activity Monitor\n- Real-time Status\n- Execution Trace"]
    PortfolioViz["📊 Portfolio Visualizer\n- Allocation Pie Chart\n- Performance Line Chart\n- Optimization Comparison"]
    RiskDash["⚠️ Risk Dashboard\n- VaR Gauge\n- Drawdown Chart\n- Correlation Heatmap\n- Stress Test Results"]
    Report["📝 Advisory Report\n- Structured Sections\n- Confidence Indicators\n- Action Items"]

    App --> Sidebar
    App --> ChatView
    App --> AgentMonitor
    App --> PortfolioViz
    App --> RiskDash
    App --> Report

    style App fill:#E8E8E8,stroke:#555,stroke-width:3px,color:#000
    style Sidebar fill:#E8E8E8,stroke:#555,stroke-width:1px,color:#000
    style ChatView fill:#4A90D9,stroke:#2C5F8A,stroke-width:2px,color:#fff
    style AgentMonitor fill:#9B59B6,stroke:#7D3C98,stroke-width:2px,color:#fff
    style PortfolioViz fill:#FFB347,stroke:#CC8A30,stroke-width:2px,color:#000
    style RiskDash fill:#FF6B6B,stroke:#CC4444,stroke-width:2px,color:#fff
    style Report fill:#2ECC71,stroke:#1E8449,stroke-width:2px,color:#fff
```

### 9.2 Data Flow — Workflow Result to UI

```mermaid
flowchart LR
    WF["⚙️ LangGraph\nWorkflow Result"]
    Parse["🔄 Parse\nAdvisoryState"]

    Chat["💬 Chat:\nsynth report text"]
    Monitor["🔍 Monitor:\nagent_trace list"]
    Portfolio["📊 Portfolio:\nallocation data"]
    Risk["⚠️ Risk:\nVaR, drawdown,\ncorrelation"]
    Report["📝 Report:\nstructured sections"]

    WF --> Parse
    Parse --> Chat
    Parse --> Monitor
    Parse --> Portfolio
    Parse --> Risk
    Parse --> Report

    style WF fill:#4A90D9,stroke:#2C5F8A,stroke-width:2px,color:#fff
    style Parse fill:#F0E68C,stroke:#BDB76B,stroke-width:2px,color:#000
    style Chat fill:#4A90D9,stroke:#2C5F8A,stroke-width:1px,color:#fff
    style Monitor fill:#9B59B6,stroke:#7D3C98,stroke-width:1px,color:#fff
    style Portfolio fill:#FFB347,stroke:#CC8A30,stroke-width:1px,color:#000
    style Risk fill:#FF6B6B,stroke:#CC4444,stroke-width:1px,color:#fff
    style Report fill:#2ECC71,stroke:#1E8449,stroke-width:1px,color:#fff
```

### 9.3 UI Components Detail

| Component               | Key Elements                                | Data Source                        |
| ------------------------ | ------------------------------------------- | ---------------------------------- |
| **Chat Interface**       | Message bubbles, streaming response, history | `synthesized_report`, chat history |
| **Agent Activity Monitor** | Status badges, step timeline, tool log     | `agent_trace`, `agent_messages`    |
| **Portfolio Visualizer** | Plotly pie chart, line chart, bar chart       | `portfolio_analysis`               |
| **Risk Dashboard**       | VaR gauge, drawdown chart, heatmap, table    | `risk_assessment`                  |
| **Advisory Report**      | Markdown sections, confidence badges, CTA    | `synthesized_report`               |

> [!CAUTION]
> The Agent Activity Monitor renders live `agent_trace` data during workflow execution. For long-running queries, implement Streamlit's `st.status` and `st.spinner` components to maintain responsiveness and prevent UI timeouts.

---

## Appendix: Color Legend

| Element            | Color     | Hex       | Usage                             |
| ------------------ | --------- | --------- | --------------------------------- |
| Supervisor         | Blue      | `#4A90D9` | Orchestration, routing            |
| Market Analyst     | Green     | `#50C878` | Market data & analysis            |
| Portfolio Manager  | Amber     | `#FFB347` | Portfolio optimization            |
| Risk Assessor      | Coral     | `#FF6B6B` | Risk quantification               |
| Synthesizer        | Purple    | `#9B59B6` | Result synthesis                  |
| ChromaDB           | Emerald   | `#2ECC71` | Vector storage                    |
| Tools              | Sky Blue  | `#3498DB` | External tools & APIs             |
| User / Dashboard   | Light Gray| `#E8E8E8` | User interface elements           |

---

> *Generated for the Financial Advisory Multi-Agent System — Last updated July 2026*
