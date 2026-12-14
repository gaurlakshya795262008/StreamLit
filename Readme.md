# Streamlit AI & Data App Playground

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![uv](https://img.shields.io/badge/Package%20Manager-uv-DE5FE9?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=flat-square&logo=pandas&logoColor=white)

A modular, production-structured collection of interactive **Streamlit** applications designed for rapid frontend prototyping in AI workflows, structured parameter configuration, responsive layouts, CSV analytics, and real-time REST API integrations.

Each module is self-contained, type-annotated, and organized with separation of concerns (page configuration, UI rendering, data/API layer, and application entrypoint).

---

## Table of Contents

1. [Repository Structure](#repository-structure)
2. [Architecture & Design Principles](#architecture--design-principles)
3. [Detailed Module Breakdown](#detailed-module-breakdown)
4. [Prerequisites & Installation](#prerequisites--installation)
5. [Running the Applications](#running-the-applications)
6. [Configuration & Secrets Management](#configuration--secrets-management)
7. [Troubleshooting](#troubleshooting)
8. [Tech Stack](#tech-stack)

---

## Repository Structure

```text
StreamLit/
├── app_with_streamlit/
│   ├── src/
│   ├── .python-version          # Pinned Python runtime version (3.13)
│   ├── 01_Basic.py              # Module 1: Core UI widgets & session state
│   ├── 02_basic.py              # Module 2: Structured configuration & JSON payload preview
│   ├── 03_basic.py              # Module 3: Multi-column layout, sidebar & cached image loader
│   ├── 04_basic.py              # Module 4: CSV uploader, KPI metrics & city-level filtering
│   ├── 05_basic.py              # Module 5: Real-time currency converter via FreeCurrencyAPI
│   ├── examples.csv             # Sample dataset for testing 04_basic.py
│   ├── pyproject.toml           # Project dependencies and build configuration
│   └── uv.lock                  # Deterministic dependency lockfile
├── .gitignore                   # Ignored virtual environments, caches, and local secrets
└── README.md                    # Main repository documentation
