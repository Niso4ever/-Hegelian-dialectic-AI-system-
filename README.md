# Hegelian Dialectic AI System (Project 7: Geopolitics)

**A recursive, dialectic agent optimized for Geopolitical Strategy and Complexity Science.**

This project uses **DSPy** and **Gemini 2.0** to execute "Hegelian Synthesis" (Thesis -> Antithesis -> Synthesis) on complex topics like Network States, Energy Arbitrage, and International Law.

## 🧠 Core Intelligence

This repository houses the **Project 7** iteration of the ELF (Entropy-Low-Friction) Agent.
*   **Golden Brain**: Includes `elf_compiled_brain.json` (Batch 8 Backup), trained on Quantum Computing, Space Law, and Bioweapons Governance.
*   **Geopolitics Module**: Specialized logic (`PoliticalSearch`, `DiplomaticIntegration`) for analyzing sovereign risks.
*   **Skill Adapter**: A modular architecture (`skill_adapter.py`) to overlay new training without overfitting the base model.

## 🚀 Installation

1.  **Clone the repo**:
    ```bash
    git clone https://github.com/Niso4ever/-Hegelian-dialectic-AI-system-.git
    cd -Hegelian-dialectic-AI-system-
    ```

2.  **Install Dependencies**:
    ```bash
    pip install dspy-ai python-dotenv google-generativeai tavily-python
    ```

3.  **Configure Keys**:
    Create a `.env` file (do NOT commit this):
    ```ini
    GEMINI_API_KEY=your_key_here
    TAVILY_API_KEY=your_key_here
    ```

## 🛠️ Usage

### Run the Geopolitical Agent
To test the agent's reasoning on topics like "Honduras Próspera" or "MENA Compute":

```bash
python test_politics.py
```

### The Architecture
*   **`ELF_Agent.py`**: The main agent pipeline.
*   **`modules/political_search.py`**: A specialized Retriever that looks for "Failed Precedents" and "Treaty Obligations".
*   **`modules/skill_adapter.py`**: Handles loading the Base Brain + Optional Skill Layers.

## 🧪 Training Data
The dataset is stored in `data/goldenset_grounded.json`. It contains verified "Traces" of high-quality reasoning that the agent learns from.

## 安全 Safety Protocol
> **CRITICAL**: Never delete `elf_compiled_brain.json` without a backup. It represents hours of optimization.
