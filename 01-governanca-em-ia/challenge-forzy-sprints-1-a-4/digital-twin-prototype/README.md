# Plataforma Forzy - Gêmeo Digital (Digital Twin)
## Governança de Inteligência Artificial e Business Analytics

![Status: Concluído](https://img.shields.io/badge/Status-Concluído-success)
![Categoria: Governança de IA](https://img.shields.io/badge/Categoria-Governança%20de%20IA-blue)
![FIAP](https://img.shields.io/badge/Instituição-FIAP-red)

Este repositório consolida o projeto de arquitetura de **Governança de IA e Dados** para a plataforma industrial **Forzy**, cujo foco é o monitoramento preditivo de motores elétricos por meio de representações tridimensionais (Gêmeos Digitais).

---

## 👥 Equipe Big 5
- Lucca Phelipe Masini
- Luiz Henrique Poss
- Igor Paixão Sarak
- Bernardo Braga Perobeli
- Felipe Stefani Honorato

---

## 🎯 Objetivo
Eliminar a "caixa-preta" (black-box) dos modelos preditivos e visuais da plataforma, entregando aos usuários de TI, Gestores e Técnicos de Fábrica um ambiente seguro, rastreável e auditável.

## 🏗️ Pilares da Arquitetura de Governança

Nossa solução de Gêmeo Digital Governado foi estruturada sobre quatro pilares críticos:

### 1. Minimização de Dados e RBAC (Accountability)
Aplicação de Segregação de Funções diretamente no espaço 3D. 
- **Técnico:** Vê apenas sua zona e alertas imediatos.
- **Gestor:** Visualiza Heatmaps e impacto financeiro.
- **Auditor:** Possui acesso restrito ao "Modo Histórico".
- **Admin TI:** Monitora a saúde dos gateways sem acessar dados industriais sensíveis.

### 2. Explicabilidade Visual (Explainability / Cadeia D-I-C-I)
A cor de um motor não muda sem justificativa técnica. O modelo exige *tooltips* explicativos sobre qualquer anomalia e explicita a margem de erro/confiança das predições, mapeando a evolução do Dado Bruto até a Inteligência Acionável.

### 3. Rastreabilidade (Traceability e Data Lineage)
Selos visuais (*Badges*) garantem ao operador que a origem do dado que ele visualiza é confiável. O projeto estabelece a diferença entre um cadastro gerado exclusivamente por IA (Visão Computacional) e um cadastro "Validado por Humano".

### 4. Mitigação de Viés (Fairness)
Criação de *Baselines Dinâmicos* para proteger motores antigos (legados) contra alarmes falsos de falha, neutralizando o "Legacy Bias" e o "Manufacturer Bias".

---

## 📂 Estrutura do Repositório

```text
/
├── README.md                      # Documentação principal
├── /docs                          # Entregas acadêmicas e relatórios em HTML/PDF
│   ├── Relatorio_Final.html       # Documento principal (ABNT / 16 pgs)
│   ├── Apresentacao_Final.html    # Apresentação via screencast
│   ├── Roteiro_Apresentacao.md    # Script da narração em áudio
│   ├── Apresentacao_Gravada.mp4   # Vídeo final para avaliação
│   └── legacy_sprint1.pdf         # Relatório legado da Sprint 1
├── /src/ui                        # Códigos-fonte da interface web
│   └── mockup_dashboard.html      # Protótipo do Gêmeo Digital (TailwindCSS/JS)
└── /assets                        # Mídia
    └── print_mockup.png           # Captura em alta resolução do dashboard final
```

---

## 🛠️ Tecnologias Utilizadas na UI
- HTML5 / Vanilla JavaScript
- Tailwind CSS (via CDN)
- FontAwesome / Google Fonts (Inter)

**Entregue como requisito da disciplina de Governança em IA e Business Analytics (FIAP - 2026).**
