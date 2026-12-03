# FORZY Digital Twin — Documentação Final (Sprint 4 | Grupo Big5)

### Integrantes da Equipe (Grupo Big5)
- **Lucca Phelipe Masini**
- **Luiz Henrique Poss**
- **Igor Paixão Sarak**
- **Bernardo Braga Perobeli**
- **Felipe Stefani Honorato**

---

## 1. Visão Geral do Projeto

Este repositório consolida a entrega final (**Sprint 4**) do **Gêmeo Digital (Digital Twin)** desenvolvido em parceria com a **FORZY** na disciplina de *Computação Quântica e Inteligência Artificial* (Challenge FIAP).

O objetivo da solução é realizar a **detecção de anomalias e predição de manutenção em motores industriais** no chão de fábrica (Indústria 4.0), combinando ingestão contínua de telemetria **IoT**, **Machine Learning Clássico (Random Forest)** e **Quantum Machine Learning (QSVC / Qiskit AerSimulator)** através de uma arquitetura híbrida ponta a ponta (*End-to-End*).

### Progressão Completa das Sprints

| Etapa | Foco Principal | Entregas e Resultados Alcançados |
| :--- | :--- | :--- |
| **Sprint 1** | Prova de Conceito (PoC) de QML | Geração de datasets simulados de ruído industrial e primeiros experimentos comparando classificadores clássicos vs. quânticos. |
| **Sprint 2** | Validação e Aprimoramento | Refinamento dos modelos (*Random Forest*, *QSVC* e *VQC*), consolidação das 4 variáveis físicas críticas e avaliação da eficiência teórica na Era NISQ. |
| **Sprint 3** | Integração (Produto Funcional) | Construção do pipeline híbrido *End-to-End* com API REST (FastAPI), simulador IoT resiliente, Dashboard em tempo real (Streamlit) e roadmap de governança. |
| **Sprint 4** | Documentação e Fechamento | Consolidação documental completa, registro de evolução pós-Sprint 3, análise crítica de métricas/custos, mapeamento de pendências/melhorias e apresentação final. |

---

## 2. Estrutura e Organização do Repositório

O repositório foi higienizado e padronizado na Sprint 4 para garantir legibilidade, rastreabilidade e reprodutibilidade imediata:

```text
├── api/                                         # Backend REST e Pipeline de Inferência Híbrida
│   ├── config.py                                # Configurações centralizadas via Pydantic Settings
│   ├── main.py                                  # Endpoints FastAPI (/sensor e /dashboard) e Repositório In-Memory
│   ├── ml_service.py                            # Serviço de inferência híbrida (Random Forest vs. QSVC + Penalidade NISQ)
│   ├── test_main.py                             # Testes de integração dos contratos da API (Status 201, 422, 200)
│   └── test_ml_service.py                       # Testes unitários das faixas de risco e penalização quântica (15%)
├── dashboard/                                   # Interface Visual do Gêmeo Digital
│   └── app.py                                   # Painel Streamlit em tempo real (KPIs de IA, Telemetria e Gráficos)
├── iot/                                         # Camada de Ingestão de Sensores Industriais
│   └── simulate_iot.py                          # Gerador de telemetria Gaussiana com Exponential Backoff (Tenacity)
├── img/                                         # Evidências Visuais e Capturas de Tela
│   ├── dashboard_top.png                        # Captura superior do Digital Twin (Diagnóstico IA e Telemetria)
│   └── dashboard_charts.png                     # Captura inferior do Digital Twin (Séries Temporais de Vibração e Risco)
├── Relatório Final - Sprint 4 - FORZY.pdf       # Documentação Final Consolidada (PDF Oficial da Entrega)
├── Apresentação Final - Sprint 4 - FORZY.pdf    # Material de Apresentação Final (PDF Oficial da Entrega)
├── requirements.txt                             # Lista completa de dependências Python para reprodutibilidade
├── run.bat                                      # Orquestrador automatizado (Windows) para iniciar todo o ecossistema
└── README.md                                    # Guia central de navegação e execução do repositório
```

---

## 3. Como Executar o Projeto

O fluxo de inicialização é automatizado para facilitar a avaliação técnica e demonstração do produto.

### Pré-requisitos
- **Python 3.9+**
- Gerenciador de pacotes **pip**

### Passo 1: Instalação das Dependências
Na raiz do projeto, execute:
```bash
pip install -r requirements.txt
```

### Passo 2: Execução Automatizada (Windows)
Dê um duplo clique no arquivo **`run.bat`** ou execute no terminal:
```cmd
run.bat
```
O orquestrador inicializará automaticamente três instâncias integradas:
1. **API FastAPI (Cérebro Híbrido):** `http://localhost:8000/docs` (Documentação interativa Swagger/OpenAPI)
2. **Simulador IoT:** Envio contínuo de pacotes JSON a cada 2 segundos com alternância entre inferência clássica e quântica.
3. **Dashboard Streamlit (Digital Twin):** `http://localhost:8501` (Abre automaticamente no navegador padrão).

---

## 4. Qualidade de Código e Testes Automatizados

O código segue princípios estritos de engenharia de software (**Clean Code**, **Single Responsibility Principle - SRP**, **Don't Repeat Yourself - DRY** e **Injeção de Dependências**).

Para executar a suíte de 7 testes automatizados (unitários e de integração) a partir da raiz do repositório:
```bash
python -m pytest api/ -v
```

---

## 5. Artefatos da Entrega Final (Sprint 4)

- 📄 **Documentação Final do Projeto (PDF):** `Relatório Final - Sprint 4 - FORZY.pdf`
- 📊 **Material de Apresentação Final (PDF):** `Apresentação Final - Sprint 4 - FORZY.pdf`
- 🔗 **Repositório Oficial no GitHub:** [https://github.com/luccamasini-AI/quantica-sprint-4](https://github.com/luccamasini-AI/quantica-sprint-4)

---
*Projeto desenvolvido pelo Grupo Big5 como encerramento do Challenge FORZY — FIAP (2026).*
