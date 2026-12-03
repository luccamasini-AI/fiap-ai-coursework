# FIAP — Projetos Acadêmicos de Inteligência Artificial (2025–2026)

Repositório consolidado, auditado e organizado **por disciplina** com as entregas acadêmicas desenvolvidas ao longo da graduação tecnológica em **Inteligência Artificial (FIAP)**.

> **Transparência de Autoria e Privacidade:** A maioria das entregas abaixo foi construída em **equipe acadêmica** (Challenge FORZY — Grupo Big 5 e Global Solutions 2026/1 e 2026/2). Os créditos de equipe foram mantidos de forma transparente e os identificadores acadêmicos individuais (RMs) foram removidos dos arquivos de texto e código para preservar a privacidade dos integrantes.

---

## Projetos Promovidos a Portfólio Independente (Destaques)

Para manter *Single Source of Truth* (sem duplicação de código), os projetos selecionados como vitrine principal residem em repositórios dedicados:

- **[RAG Chatbot API](https://github.com/luccamasini-AI/rag-chatbot)** — Arquitetura RAG com FastAPI, Qdrant, OpenAI API, Clean Architecture, Docker e CI/CD.
- **[Pneumonia Detection VAE](https://github.com/luccamasini-AI/pneumonia-detection-vae)** — Triagem médica com VAE, heatmaps, Human-in-the-Loop e monitoramento de drift ([App ao vivo](https://checkpoint1-pneumonia.streamlit.app/)).
- **[Spatial Climate Monitoring](https://github.com/luccamasini-AI/spatial-climate-monitoring)** — Monitoramento climático em tempo real via Open-Meteo em arquitetura de 5 camadas ([App ao vivo](https://luccamasini-ai-monitoramento-clim-e-an-espacial-app-y12jdb.streamlit.app/)).

---

## Mapa de Disciplinas

| # | Disciplina | Projetos / Entregas Incluídas | Principais Tecnologias |
|---|---|---|---|
| 01 | [`01-governanca-em-ia/`](./01-governanca-em-ia/) | Challenge FORZY (Sprints 1–4 + Simulador HTML + Gêmeo Digital), CP1 Ford (Segmentação), GS 2026/1 e Hub Integrador ZelaAI (GS 2026/2) | Governança de IA, Medallion, SLOs, Python, HTML/JS, Scikit-Learn |
| 02 | [`02-generative-ai/`](./02-generative-ai/) | GS 2026/1 e ZelaAI Descarte Certo (GS 2026/2) | LLMs, Prompt Engineering, APIs Generativas, Python |
| 03 | [`03-nlp-e-chatbots/`](./03-nlp-e-chatbots/) | Pipeline RAG (GS 2026/1) e Módulo NLP ZelaAI (GS 2026/2) | RAG, Embeddings, Vector DB, NLP, Python |
| 04 | [`04-ai-for-rpa/`](./04-ai-for-rpa/) | Agent-RPA (GS 2026/1) e Pipeline de Triagem RPA com testes `pytest` (GS 2026/2) | Python, Agentes LLM, Automação, Pytest, Clean Code |
| 05 | [`05-visao-computacional/`](./05-visao-computacional/) | Notebook GS 2026/1 e CitizenTech MobileNetV3 (GS 2026/2) | PyTorch, MobileNetV3, OpenCV, Streamlit |
| 06 | [`06-front-end-e-apis/`](./06-front-end-e-apis/) | Link para Spatial Climate Monitoring (GS 2026/1) e ZelaAI Full-Stack FastAPI + Streamlit (GS 2026/2) | FastAPI, Pydantic, Streamlit, Docker, Pytest |
| 07 | [`07-computacao-quantica/`](./07-computacao-quantica/) | Challenge FORZY Sprints 1–4 (Hybrid QML + API/Dashboard/IoT), GS 2026/1 e GS 2026/2 | QML, Python, FastAPI, Streamlit, Notebooks |
| 08 | [`08-iot-e-physical-computing/`](./08-iot-e-physical-computing/) | AstroAgro Simulator (GS 2026/1) e OuviAI IoT (GS 2026/2) | Python, SQL, Telemetria Simulada, IoT |
| 09 | [`09-cluster-e-neuromorphic/`](./09-cluster-e-neuromorphic/) | NeuroSpace Alert (GS 2026/1) e Clusterização ZelaAI (GS 2026/2) | Clustering, Unsupervised Learning, Python |

---

## Política de Artefatos e Higiene (MLOps & Segurança)

Este repositório segue integralmente as diretrizes do **`ai-engineering-playbook`**:
- **Zero segredos versionados:** Nenhum arquivo `.env` real ou credencial é commitado (apenas templates `.env.example`).
- **Model Artifacts fora do histórico Git:** Os pesos treinados do classificador de rachaduras em concreto (`concrete_crack_mobilenetv3.pth`, 5.93 MB) estão hospedados na **GitHub Release [`v1.0.0-models`](https://github.com/luccamasini-AI/fiap-ai-coursework/releases/tag/v1.0.0-models)** — veja instruções em [`05-visao-computacional/gs-2026-2-zelaia-citizentech/artifacts/model/README.md`](./05-visao-computacional/gs-2026-2-zelaia-citizentech/artifacts/model/README.md).
- **Zero bloat regenerável:** Bancos locais (`chroma.sqlite3`, `cmapss_dataset.sqlite`), datasets brutos de terceiros, vídeos (`.mp4`/`.mkv`), caches (`__pycache__`, `.pytest_cache`) e diretórios `.git` internos foram excluídos.
