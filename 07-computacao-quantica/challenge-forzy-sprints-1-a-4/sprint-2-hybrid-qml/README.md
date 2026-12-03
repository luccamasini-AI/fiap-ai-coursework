# 🏭 Digital Twin & Manutenção Preditiva com Quantum Machine Learning (QML)

<p align="center">
  <img src="https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen" />
  <img src="https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Qiskit-1.0-purple?logo=ibm&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-1.3+-orange?logo=scikit-learn&logoColor=white" />
</p>

## 📌 Sobre o Projeto

Este projeto desenvolve uma **Prova de Conceito (PoC) avançada de um Gêmeo Digital (Digital Twin)** para manutenção preditiva de motores industriais. O foco técnico da solução é a implementação e o benchmarking de uma **Arquitetura Híbrida (Clássico-Quântica)**. 

Os algoritmos foram submetidos a testes de estresse com injeção de ruído, *drift* temporal e dados adversariais, simulando cenários complexos do chão de fábrica na atual Era NISQ (*Noisy Intermediate-Scale Quantum*).

## 🚀 Arquitetura da Solução

O pipeline de dados foi desenhado focado em **escalabilidade industrial** e **robustez**:

1. **Dataset Expandido (IoT):** 5.000 amostras simulando 9 sensores físicos (vibração, temperatura, pressão, harmônicos, etc.).
2. **Fatores de Estresse:** Injeção de Ruído Gaussiano (SNR 10-30dB) e *Drift* Temporal de sensores, simulando degradação do hardware.
3. **Pré-Processamento Clássico:** Extração analítica de features (RMS, Curtose, Entropia Espectral) e Redução de Dimensionalidade com PCA (4 features focais).
4. **Modelagem Híbrida (Benchmarking):** 
   - **Machine Learning Clássico:** Random Forest, SVM, Gradient Boosting e Multi-Layer Perceptron (MLP).
   - **Quantum Machine Learning (QML):** QSVC (*Quantum Support Vector Classifier*) e VQC (*Variational Quantum Classifier*) rodando sobre *Pauli* e *ZZ Feature Maps* usando simulação `statevector`.

## 📊 Principais Resultados e Descobertas

O benchmarking multicenários (Binário e Multiclasse) comprovou empiricamente as limitações e os potenciais do QML na atual geração de hardware (simulado):

- **Modelos Clássicos** obtiveram **F1-Score > 0.95** processando a base completa em menos de 4 segundos.
- **Modelos Quânticos** sofreram degradação de performance frente ao ruído simulado e ao alto custo computacional atual, obtendo F1-Scores abaixo de 0.65 e exigindo alta latência para inferências.

> **💡 Conclusão Arquitetural:** 
> Embora a computação clássica seja superior no hardware atual para esta volumetria ruidosa, a arquitetura do Gêmeo Digital atingiu seu objetivo de P&D: **O sistema está estruturalmente pronto e validado para plugar Processadores Quânticos Tolerantes a Falhas (FTQC)** num futuro próximo, sem necessidade de refatoração do *core* do sistema.

## 📁 Estrutura do Repositório

- `FORZY_Sprint2_Hybrid_QML.ipynb`: Notebook Jupyter principal contendo todo o pipeline (extração, treinamento, kernel quântico e visualização).
- `FORZY_Relatorio_Final_Sprint2.pdf`: Relatório contendo a documentação arquitetural profunda e análise dos resultados.
- `/Resultado dos treinamentos/`: Gráficos gerados nas simulações (Matrizes de Confusão, F1-Score e Custo-Benefício).

## ⚙️ Como Executar (Google Colab)

O projeto foi configurado para rodar diretamente na nuvem, facilitando o gerenciamento de dependências quânticas.

1. Faça o upload do arquivo `FORZY_Sprint2_Hybrid_QML.ipynb` para o Google Colab.
2. Certifique-se de usar um ambiente de CPU padrão (ou T4 GPU para acelerar o backend clássico).
3. Instale as dependências na primeira célula:
   ```bash
   pip install qiskit qiskit-machine-learning pylatexenc
   ```
4. Execute as células em sequência. O notebook irá gerar automaticamente o dataset IoT simulado e realizar o benchmarking completo.

---
*Desenvolvido por Lucca Masini e equipe.*
