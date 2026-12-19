# Multi-Agent FSI Resilience & Compliance Auditor

A production-ready Multi-Agent system developed using the Vertex AI Agent Engine SDK to automate enterprise compliance reviews for financial services (FSI) customers.

## 🚀 Architecture Design

The system implements the **Coordinator-Subagent design pattern**:
* **TAM Compliance Coordinator (Coordinator Agent):** Entrypoint agent that handles incoming configurations, manages sequential execution, and packages findings into high-quality TAM client advisories.
* **Config Parser Subagent (Subagent A - `Gemini 1.5 Flash`):** Strips complex raw Terraform or K8s manifests down to a key structural configuration JSON payload.
* **FSI Compliance Auditor Subagent (Subagent B - `Gemini 1.5 Pro`):** Runs deep reasoning evaluations over the parsed config checking against regulatory frameworks (DORA, high-availability, backups, CMEK).

## 📊 Alignment with L200 Evaluation Matrix

* **Tool & Interface Design:** Employs explicit descriptive docstrings and rigid schemas constraining model execution paths.
* **Multi-Agent Patterns (Orchestration & Logic):** Avoids monolithic bloat by distributing parsing, auditing, and executive synthesis into discrete functional agents.
* **Strategic Model Routing:** Features optimized model dispatch (using fast, low-cost `gemini-1.5-flash` for token-heavy parsing, while reserving `gemini-1.5-pro` for reasoning-intensive regulatory evaluation).
