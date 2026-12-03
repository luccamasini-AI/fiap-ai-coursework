# Plataforma Forzy — Gêmeo Digital Governado e Operação Contínua (Sprints 1 a 4)

> **Disciplina:** Governança em IA e Business Analytics / Inteligência Operacional e Governança da Decisão — FIAP (2026)  
> **Equipe:** Grupo Big 5 (Squad DevData)  
> **Vídeo de Defesa (Retrospectiva Sprints 1 a 4 — YouTube Não Listado):** https://youtu.be/nVLywSxVZyw  
> *(Link histórico da Sprint 3: https://youtu.be/j-zcFl8bCck)*

---

## 1. Propósito e Visão do Produto Analítico

A **Forzy Twin Engine** é uma plataforma de monitoramento preditivo e Gêmeo Digital (*Digital Twin*) para motores elétricos industriais (ativo de referência: **Motor de Exaustão WEG `MOT-EX-01`**, Galpão Sul, conectado via Edge Gateway **`GTW-02`**).

Este repositório materializa os **Princípios 7 (Eliminar o Heroísmo)** e **12 (Reprodutibilidade: versionar dados, código e configuração)** do **Manifesto DataOps**. Toda regra de negócio, limiar físico de anomalia (ISO 10816), trava de segurança (*Circuit Breaker*), matriz de acesso (**RBAC**) e contrato do Assistente Conversacional (**RAG**) estão declarados como código e documentados neste repositório para que qualquer engenheiro ou operador execute diagnósticos, auditorias ou *rollbacks* sem depender de conhecimento retido na cabeça de um único especialista ("herói de plantão").

---

## 2. Arquitetura do Repositório (Documentação Viva)

| Arquivo | Função na Operação Contínua |
| :--- | :--- |
| [`metric_contract.yaml`](./metric_contract.yaml) | **Contrato de Métricas Versionado (SemVer `v2.1.0`)**: Define os limiares da norma ISO 10816 (`> 4.5 mm/s`, `> 90 °C`, `> 1.0 g`), janela de *debounce* (180s), gatilhos do *Circuit Breaker* (`CB-01` a `CB-04`), *Quality Gates* da arquitetura Medallion, SLOs e regras de filtro RBAC do RAG. |
| [`Forzy_Simulator.html`](./Forzy_Simulator.html) | **Simulador Interativo da Plataforma (Sprints 2, 3 e 4)**: Contém o Gêmeo Digital 3D/2D do `MOT-EX-01`, simulação de *Threshold*, *Circuit Breaker*, **Assistente Conversacional RAG Governado** (com citação estrita de fonte WEG e botões HITL), **Painel de Observabilidade (4 Dimensões)**, *Changelog* e *Banner de Mudança Major*. |
| [`Apresentacao_Sprint4.html`](./Apresentacao_Sprint4.html) | **Material Gráfico de Apoio (Retrospectiva Sprints 1 a 4)**: Slides interativos em HTML escuro/laranja com os recortes visuais da aplicação embutidos e integração direta com o simulador para o Vídeo de Defesa. |
| [`Relatório unificado Sprints 1 a 4.pdf`](./Relatório%20unificado%20Sprints%201%20a%204.pdf) | **Documentação Técnica Final Consolidada (PDF — Capítulos 1 a 14, 36 páginas)**: Relatório completo revisado e normatizado (ABNT/FIAP), incluindo Link do Vídeo na Capa, Lista de Figuras, Lista de Tabelas, Sumário, Governança do Assistente RAG, Matriz RACI, Pipeline Medallion, SLOs, Postmortem Blameless, Squad DevData e Maturidade DAMA-DMBOK2. |

---

## 3. Squad DevData — Grupo Big 5 (Alocação e Fronteiras de Escopo)

Para evitar gargalos operacionais e conflitos de responsabilidade (*Accountability*), o squad opera sob fronteiras explícitas de escopo:

1. **Lucca Phelipe Masini — *Data Product Owner (DPO)***
   - **Escopo:** Priorização do backlog de governança, gestão do *Error Budget* junto ao negócio, comunicação oficial de *Feature Freeze* à Forzy e aprovação de mudanças `MAJOR` de produto.
   - **Fora do Escopo:** Alterar código de pipelines de ingestão IoT, editar pesos de redes neurais ou aprovar *pull requests* técnicos sem validação de QA.
2. **Luiz Henrique Poss — *Data Engineer***
   - **Escopo:** Sustentação da ingestão MQTT no Edge Gateway `GTW-02`, arquitetura Medallion (Bronze, Silver e Gold), sincronia NTP e implementação física do Primeiro *Quality Gate*.
   - **Fora do Escopo:** Definir limiares normativos de engenharia mecânica sozinho ou alterar permissões de usuários finais no provedor de identidade (OIDC).
3. **Igor Paixão Sarak — *Data Analyst / Data Scientist***
   - **Escopo:** Calibração do *Baseline* Dinâmico por ativo (`Forzy_VibNet_v2.1`), curadoria do OCR (`Forzy_OCR_v1.4`), indexação vetorial de manuais WEG para o RAG e monitoramento de *Data/Concept Drift*.
   - **Fora do Escopo:** Realizar *deploy* direto em produção sem passar pelos *Gates de Promoção* ou intervir fisicamente na manutenção do motor no galpão.
4. **Bernardo Braga Perobeli — *Quality Engineer (QA de Dados e IA)***
   - **Escopo:** Manutenção do *Golden Dataset*, execução automatizada do *Minimum Acceptance Test (MAT)*, Linter Semântico sobre o `metric_contract.yaml` e auditoria de *Faithfulness* (citação de fonte) do Assistente RAG.
   - **Fora do Escopo:** Desenvolver novas *features* de interface ou suprimir alertas de falha nos testes de regressão para acelerar entregas.
5. **Felipe Stefani Honorato — *DevData Coach***
   - **Escopo:** Automação da esteira CI/CD (*Canary Deploy*, *Secret Scanning*), manutenção do Painel de Observabilidade (4 dimensões), condução de *Postmortems Blameless* e guarda da documentação viva no repositório.
   - **Fora do Escopo:** Assumir papel de plantonista único ("herói") ou aprovar exceções de segurança fora do fluxo automatizado.

---

## 4. Runbook Operacional Anti-Heroísmo (Playbook de Incidentes e Rollback)

Qualquer membro do squad consegue diagnosticar e reverter incidentes críticos seguindo os passos padronizados abaixo:

### 4.1 Acionamento de Rollback Imediato (Mudança MAJOR ou Falha no Canary Deploy)
Caso uma nova versão do modelo preditivo (`Forzy_VibNet`) ou da Base de Conhecimento do RAG apresente queda de confiança (`< 80%`) ou violação de SLO durante o *Canary Deploy* (10% dos motores do Setor Sul):
1. Autenticar-se com o perfil **Administrador de TI** e verificar no **Painel de Observabilidade** a dimensão afetada (Integridade ou Performance).
2. Reverter o ponteiro de versão no [`metric_contract.yaml`](./metric_contract.yaml) para a tag estável anterior (`v2.0.0` / `Forzy_VibNet_v2.0` na reversão da MINOR `v2.1.0`, ou `v1.0.0` / `Forzy_VibNet_v1.4.2` na reversão da MAJOR `v2.0.0`).
3. No cabeçalho do [`Forzy_Simulator.html`](./Forzy_Simulator.html), acionar o protocolo de reversão de versão para restaurar os limiares validados e notificar os operadores em turno.

### 4.2 Tratamento de Quarentena no Primeiro Quality Gate (Bronze → Silver)
Quando pacotes do `GTW-02` são barrados no *Quality Gate* (ex.: leitura térmica `<= 5.0 °C`, constante sem variação decimal por 60s, `ERR NaN` ou *Confidence Score* do OCR `< 80%`):
- O pipeline desvia automaticamente o registro para `s3://forzy-datalake/quarantine/iot_dlq/`.
- O **Circuit Breaker** trava a emissão automática de Ordem de Serviço pelo RPA e exibe o alerta amarelo `"Análise Tácita Requerida"` para o Técnico de Operação.
- Nenhuma intervenção manual no banco de produção é permitida; a correção ocorre via classificação na interface (HITL), que retroalimenta o *Feature Store*.

---

## 5. Como Executar o Simulador e a Apresentação Localmente

Não há dependência de *build* externo. Para inspecionar a aplicação governada:
1. Abra [`Apresentacao_Sprint4.html`](./Apresentacao_Sprint4.html) em qualquer navegador moderno (recomendado tela cheia `F11`) e navegue com as setas do teclado (`←` / `→`).
2. Ou abra diretamente [`Forzy_Simulator.html`](./Forzy_Simulator.html) e utilize a barra de cenários no canto superior direito para alternar entre:
   - `1. Normal (Operação Nominal)`
   - `2. Anomalia Crítica (Threshold > 4.5 mm/s + OS Automática RPA)`
   - `3. Circuit Breaker (Spike / Incerteza < 80% + Handoff Tácito)`
   - `4. Assistente RAG Governado (Citação de Fonte WEG + Filtro RBAC + Log Trace ID)`
   - `5. Painel de Observabilidade (4 Dimensões + SLOs / Error Budget + Medallion)`
