# 🏗️ Unified Asset & Operations Brain
**ET AI Hackathon 2.0 — Phase 2: Master Prototype Submission**

> **Problem Statement 8:** AI for Industrial Knowledge Intelligence: Unified Asset & Operations Brain  
> **Team Name:** BROZZZ  
> **Lead Developer:** Rudra Pratap Singh (Uttaranchal Institute of Technology)  

---

## 🎯 Project Overview
In modern heavy industrial complexes (steel plants, oil refineries, power grids), maintenance technicians and safety managers lose up to 35% of their working hours sifting through fragmented paper manuals, work order logs, and regulatory guidelines.

**The Unified Asset & Operations Brain** is a Streamlit-powered industrial intelligence system built on Google AI Studio's **Gemini 1.5 Flash** and **Gemini 1.5 Pro** models. It ingests heterogeneous plant documentation—including PDFs, CSV logs, and OEM manuals—to provide instant, 100% cited operational support directly to floor technicians and safety officers.

---

## ✨ Key Features & Scope

| Module | Engine | Description | Priority |
| :--- | :--- | :--- | :--- |
| **📂 Multimodal Vault** | PyPDF2 / In-Memory Parsing | Ingests PDF manuals, maintenance logs, and text files into active operational context. | **P0 (MVP Core)** |
| **💬 Expert Copilot** | `gemini-1.5-flash` | Low-latency conversational assistant delivering technical steps with strict line-item citations and LOTO safety protocols. | **P0 (MVP Core)** |
| **🔍 Autonomous RCA** | `gemini-1.5-pro` | Correlates active machine symptoms with historical logs to output Probable Cause, Immediate Action, and Preventive Standards. | **P0 (MVP Core)** |
| **🛡️ Compliance Audit** | Audit Logic Engine | Audits active permits-to-work (PTW) against statutory safety frameworks (e.g., Factory Act, OISD). | **P1 (Advanced)** |

---

## 🛠️ System Architecture & Workflow

1. **Ingestion & Vault:** The user uploads PDF operating manuals or CSV work logs via the sidebar.
2. **Context Assembly:** `PyPDF2` extracts page-indexed text blocks tagged with exact metadata `[Doc: filename | Page: X]`.
3. **Grounded Inference:**
   - **Gemini 1.5 Flash** processes user queries under strict safety mandates (PPE, Lock-Out/Tag-Out enforcement, explicit citations, fallback handling if unverified).
   - **Gemini 1.5 Pro** runs heavy multi-point correlation across historical logs for Root Cause Analysis (RCA).

---

## 🚀 Quickstart & Installation

### 1. Prerequisites
- Python 3.10 or higher
- A valid Google AI Studio API Key ([Get API Key](https://aistudio.google.com/))

### 2. Clone Repository
```bash
git clone [https://github.com/YOUR_GITHUB_USERNAME/BROZZZ-PS8-Unified-Asset-Brain.git](https://github.com/YOUR_GITHUB_USERNAME/BROZZZ-PS8-Unified-Asset-Brain.git)
cd BROZZZ-PS8-Unified-Asset-Brain

