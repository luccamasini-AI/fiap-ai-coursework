# Registro de Aprendizado: Arquitetura e Governança em IA (Case Ford)

> **Propósito deste documento:** Consolidar as decisões arquiteturais, os fundamentos de Machine Learning e os conceitos de MLOps explorados durante o desenvolvimento do modelo de retenção da Ford. Este registro serve como base de conhecimento (Second Brain) para consultas e implementações futuras.

## 1. O Paradigma do Dia Zero (D0)
**O Desafio:** Prever a fidelidade de um cliente no exato momento da compra do carro (D0), quando ainda não existem dados históricos de comportamento (ida à concessionária, revisões, etc.).
**O Aprendizado:** Tentar prever retenção usando apenas atributos demográficos ou do veículo (idade, valor da NF) gera modelos frágeis e enviesados. A solução arquitetural foi buscar o comportamento no passado e injetar essa inteligência no presente, exigindo um pipeline de múltiplas fases.

## 2. Separação de Responsabilidades (Pipeline Dual)
Para evitar que o modelo tentasse "adivinhar" perfis sem base matemática e para prevenir *Data Leakage* (vazamento de dados do futuro para o passado), adotamos uma arquitetura *Dual-Stage*:
- **Etapa Offline (K-Means):** Roda sobre o histórico massivo de 24 meses. Seu único objetivo é descobrir a "verdade" (Ground Truth), agrupando os clientes em 4 perfis comportamentais reais (Fiel, Abandono, Esquecido, Econômico). Isso se torna a nossa **variável alvo dinâmica (Y)**.
- **Etapa Online (Classificador - Random Forest):** Treinado exclusivamente com variáveis do Dia Zero, tendo como alvo o resultado do K-Means. O modelo não precisa mais "adivinhar" o comportamento, ele apenas mapeia a correlação entre os dados da compra e o cluster final.

## 3. A Necessidade do Feature Store
Um simples endpoint de API não seria suficiente para orquestrar esse fluxo devido a duas limitações: Latência e Estado.
- **Offline Store (Batch):** Necessário para armazenar o cálculo pesado do K-Means, que consome anos de histórico e recalcula o rótulo periodicamente.
- **Online Store (Real-time):** Necessário para servir os dados estáticos do cliente no exato instante em que o vendedor emite a nota fiscal (em milissegundos).
- **O Ganho de Engenharia:** O Feature Store garante que o código que trata a variável na hora do treino seja o mesmo que trata na hora da inferência, eliminando discrepâncias.

## 4. Glossário de MLOps Desmistificado
*   **Training-Serving Skew (Assimetria Treino/Inferência):** Ocorre quando o dado consumido na produção sofre uma transformação sutilmente diferente da que ocorreu no treinamento. (Ex: O cientista preenche nulos com a média no Python, mas o desenvolvedor Front-End preenche nulos com zero na API REST). O Feature Store mitiga isso centralizando o processamento.
*   **Data Leakage (Vazamento de Dados):** Ocorre quando o modelo de classificação "enxerga" acidentalmente variáveis que ele não deveria ter acesso na hora da predição (ex: usar quantidade de revisões para prever retenção no D0).
*   **Drift Estrutural:** Degradação do modelo motivada por mudanças no comportamento da sociedade ou mercado (ex: carros elétricos alterando a frequência mecânica). A acurácia do modelo original não cai, mas ele passa a classificar uma realidade que não existe mais.
*   **Continuous Training:** Pipeline engatilhado que recalcula a matemática da base (reavaliando o *Silhouette Score* do K-Means). Caso o Drift Estrutural ocorra, os clusters se quebram e o sistema se auto-retreina.

## 5. Resultado Pragmático
Modelos não servem apenas para buscar acurácia, mas para gerar otimização financeira (*ROI*). O projeto obteve 69% de Acurácia Global e **0.88 de F1-Score** na identificação de clientes Fiéis. Isso permite à Ford investir seu orçamento de marketing preditivo apenas onde há retorno real garantido, anulando gastos no cluster de "Abandono".
