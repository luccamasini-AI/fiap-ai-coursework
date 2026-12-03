# Corpus de Documentos Externos (RAG — GS 2026/1)

Os manuais técnicos de terceiros (IEA, EPE, CBIC, PROCEL, ANA, PBE Edifica, USGBC LEED, Vanzolini AQUA-HQE) e o índice vetorial regenerável (`chroma.sqlite3`, ~45 MB) foram removidos do versionamento Git por boas práticas de **Higiene de Repositório** e direitos autorais de terceiros.

## Como reconstruir a base vetorial localmente
1. Baixe os PDFs públicos de referência (eficiência energética, conservação de água e certificações prediais) nesta pasta (`RAG/PDF/`).
2. Configure `.env` a partir de `.env.example`.
3. Execute o notebook/pipeline de ingestão em `03-nlp-e-chatbots/gs-2026-1-rag/` para gerar o banco vetorial local.
