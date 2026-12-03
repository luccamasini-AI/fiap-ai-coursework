# FORZY Digital Twin - Relatório de Estratégia e Governança (Sprint 3)
**Equipe:** Big5
**Projeto:** Gêmeo Digital para Manutenção Preditiva
**Data:** Agosto de 2026

---

## 1. Introdução e Visão Atual

A Sprint 3 consolidou a fundação técnica do projeto **FORZY**, implementando o pipeline End-to-End da aplicação de Gêmeo Digital. Com o fluxo híbrido (Machine Learning Clássico e Quântico) comprovado em um ambiente de desenvolvimento local (In-Memory State), o projeto provou a viabilidade da predição de falhas com sensores (vibração, temperatura, pressão e harmônicos).

No entanto, para transformar essa Prova de Conceito (PoC) em um produto viável para a Indústria 4.0 (chão de fábrica real), duas frentes críticas precisam ser endereçadas: a **latência de rede/processamento** e a **conformidade com o manuseio de dados (LGPD)**. Este relatório delineia o roadmap para ambas.

---

## 2. Roadmap Tecnológico: Transição para Edge Computing

O modelo atual, onde todos os dados de IoT são enviados para a nuvem/API central para processamento contínuo, não é escalável para uma fábrica com centenas de motores gerando telemetria em milissegundos. A dependência de internet constante e a latência de comunicação podem resultar em alertas atrasados, culminando em quebras de maquinário.

### 2.1 A Solução: Edge Computing (Computação de Borda)
A transição exigirá deslocar a inteligência de inferência para perto da fonte geradora de dados (o motor industrial).

**Passos para Implementação (Sprint 4+):**
1. **Edge Gateways e Microcontroladores:** Instalar dispositivos como o Raspberry Pi ou hardwares industriais embarcados no próprio maquinário.
2. **Implantação do Modelo na Borda (Edge AI):** 
   - Os modelos atuais (Random Forest e o circuito de SVM Quântico pré-treinado) deverão ser quantizados e otimizados (ex: via *TensorFlow Lite* ou *ONNX Runtime*) para rodar nativamente nos microcontroladores.
   - O sensor IoT não enviará mais o fluxo bruto de vibração/temperatura para o servidor.
3. **Comunicação Orientada a Eventos:** O Edge Gateway apenas se comunicará com o servidor central (a API FastAPI) quando uma **anomalia for detectada** ou em janelas espaçadas de tempo (ex: a cada 1 hora) para sincronização do painel no Streamlit, economizando largura de banda (Bandwidth).

---

## 3. Diretrizes de Privacidade e Conformidade (LGPD)

Embora o projeto FORZY lide majoritariamente com dados industriais (vibração, pressão), projetos de IoT no chão de fábrica frequentemente acabam capturando metadados operacionais que esbarram na Lei Geral de Proteção de Dados (LGPD).

### 3.1 Riscos de Privacidade Identificados
- **Monitoramento do Trabalhador:** Horários de ativação do maquinário podem ser usados para rastrear o desempenho ou jornada de trabalho de funcionários específicos (operadores da máquina), o que caracteriza processamento de dado pessoal indireto.
- **Vazamento Estratégico:** A exposição de dados em trânsito pode revelar segredos industriais.

### 3.2 Plano de Mitigação
1. **Anonimização no Ponto de Origem (Edge):**
   - Garantir que o payload JSON não contenha metadados (IDs de usuários logados no terminal, matrículas de operadores ou timestamps extremamente granulares que permitam cruzar dados com catracas de ponto).
2. **Criptografia TLS/SSL e Zero Trust:**
   - Todo dado enviado do Edge para a API deverá ser criptografado em trânsito usando HTTPS/WSS (WebSockets Seguros).
   - O uso de API Keys rotativas garantirá que apenas sensores autorizados enviem dados ao backend.
3. **Data Minimization (Minimização):**
   - O repositório central deve adotar políticas de TTL (*Time to Live*), deletando logs brutos de sensores saudáveis e retendo permanentemente apenas amostras de anomalias necessárias para o re-treinamento dos modelos (MLOps).

---

## 4. Conclusão

A arquitetura estabelecida na Sprint 3 garantiu que os fundamentos lógicos e a infraestrutura híbrida estivessem intactos. Com os passos estabelecidos neste relatório, o projeto FORZY caminhará para uma maturidade industrial, garantindo resposta em tempo real, economia de banda (através do Edge Computing) e aderência estrita às legislações de privacidade.
