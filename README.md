# Sales KPI Swarm

A production-grade multi-agent system powered by LangGraph and Gemini for extracting, processing, and narrating sales data dynamically. This system decouples deterministic data processing from LLM-based reasoning, utilizing a cyclic graph with a conditional feedback loop to ensure data integrity and prevent hallucinations.

## 🏗️ Architecture

The system uses a **Directed Cyclic Graph (DAG)** powered by `LangGraph`, where each node represents a specialized agent. The nodes are connected as follows:

1. **Intent Agent**: Interprets the user's natural language query and extracts specific filters (Region, Product, Status, etc.).
2. **Data Agent**: Uses Pandas to execute deterministic data filtering on a dataset based on the extracted intent.
3. **KPI Agent**: Calculates core metrics (Total Revenue, Win Rate, Average Deal Size, etc.) from the filtered data.
4. **Parallel Execution**:
   - **Viz Agent**: Analyzes the KPI metrics and recommends an optimal chart type for visualization.
   - **Narrator Agent**: Drafts a human-readable summary of the performance metrics.
5. **Verifier Agent**: Reviews the narrative against the raw KPI metrics for accuracy. 
   - *Conditional Feedback Loop*: If the verifier detects hallucinations or major inaccuracies, it routes the flow back to the **Narrator Agent** for revision.
   - If accurate, it routes to `END`.

### 🔄 Node Connection Flowchart

```mermaid
graph TD
    START((START)) --> intent_agent[Intent Agent]
    
    intent_agent --> data_agent[Data Agent]
    data_agent --> kpi_agent[KPI Agent]
    
    kpi_agent --> viz_agent[Viz Agent]
    kpi_agent --> narrator_agent[Narrator Agent]
    
    viz_agent --> verifier_agent[Verifier Agent]
    narrator_agent --> verifier_agent
    
    verifier_agent -- "Issues Detected" --> narrator_agent
    verifier_agent -- "Accurate" --> END((END))
```

## 🚀 Onboarding & Setup

Follow these steps to get the project running locally on your machine.

### Prerequisites
- Python 3.9+
- A valid Google AI Studio API Key

### 1. Clone the repository
```bash
git clone https://github.com/1shu1iwari-crypto/sales-kpi-swarm.git
cd sales-kpi-swarm
```

### 2. Set up the Virtual Environment
```bash
python -m venv .venv
# Activate on Windows:
.venv\Scripts\activate
# Activate on Mac/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the `src/` directory (i.e. `src/.env`) and add your Google API key:
```env
GOOGLE_API_KEY="AIzaSy_YOUR_API_KEY_HERE"
```
*(Note: Ensure you are using a Gemini API key from Google AI Studio, as Google Cloud keys might cause 404/Quota errors).*

### 5. Run the Swarm
Execute the main script to initialize the graph and run the query:
```bash
python main.py
```

## 🛠️ Project Structure
- `main.py` - Entry point to compile and execute the graph.
- `src/`
  - `graph.py` - Defines the graph topology, state schema, and edges.
  - `state.py` - Defines the `SalesAgentState` dictionary structure.
  - `config.py` - Manages LLM instantiation (`gemini-2.5-flash`).
  - `agents/` - Houses the LLM reasoning nodes (Intent, Narrator, Viz, Verifier).
  - `tools/` - Houses the deterministic execution nodes (Data, KPI).
