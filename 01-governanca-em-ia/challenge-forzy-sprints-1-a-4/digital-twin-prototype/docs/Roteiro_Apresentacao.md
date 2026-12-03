# Roteiro de Apresentação (Vídeo de Defesa) - Final Consolidado
**Projeto:** Forzy - Governança em IA e Business Analytics
**Tempo Estimado:** 4 a 5 minutos.
**Dica Geral:** Fale com calma, com postura de quem está apresentando um projeto de portfólio maduro. Transmita a segurança de que o time não desenhou apenas telas, mas arquitetou as regras profundas que evitam o caos operacional.

---

### [00:00 - 00:45] SLIDE 1: Capa & SLIDE 2: A Origem (User Story)

**Ação:** *Inicie a gravação no OBS exibindo o Slide 1 (Capa). Faça a introdução e avance para o Slide 2.*

**Roteiro:**
"Olá professores. Sou o Lucca e, em nome da equipe Big 5, apresento a Arquitetura de Governança Final Consolidada para a plataforma industrial Forzy. Nosso foco é garantir total transparência, rastreabilidade e segurança na operação do nosso Gêmeo Digital.

O nosso norte para desenvolver esta arquitetura foi a dor real da TI, traduzida nesta User Story (apontar para o slide 2). O Administrador de TI exige que a visualização de dados obedeça a regras estritas de compliance. Se a plataforma exibe um alerta crítico de um motor, de onde veio a informação? A predição da IA é confiável? Alguém validou isso? Toda a nossa interface foi construída para responder a essas perguntas."

---

### [00:45 - 02:00] SLIDE 3: Explicabilidade (Explainability)

**Ação:** *Avançar para Slide 3.*

**Roteiro:**
"O nosso primeiro pilar aplicado à interface foi a Explicabilidade. 
No chão de fábrica virtual, quando o técnico observar que o ícone de um motor, como o MOT-EX-01, transicionou de verde para vermelho, isso não pode gerar dúvida.

Para isso, implementamos os **Disclaimers Visuais**. Na planta baixa, a cor não muda sem contexto. Um tooltip obrigatório sempre acompanha o ícone alertando o motivo técnico, por exemplo: 'Vibração excede limite WEG em 87%'. Além disso, deixamos claro a temporalidade do dado, com etiquetas como 'D+0: Real-Time', e a precisão do modelo preditivo para que o operador saiba a margem de erro."

---

### [02:00 - 03:00] SLIDE 4: Rastreabilidade (Traceability e Data Lineage)

**Ação:** *Avançar para Slide 4.*

**Roteiro:**
"O segundo pilar foi a Rastreabilidade, focando na Linhagem do Dado visual.
O operador não deve tomar decisões críticas sem saber a origem do dado que ele visualiza. 

Por isso, inserimos **Selos (Badges) Visuais** na interface. Um selo informa se a configuração daquele motor foi 'Validada por Humano' ou se foi um 'Cadastro feito exclusivamente pela IA'. 
Além disso, toda movimentação ou associação de uma Tag no Gêmeo Digital é amarrada a um log invisível contendo o ID do usuário (Accountability), o evento e a hora sincronizada, evitando fraudes operacionais."

---

### [03:00 - 04:00] SLIDE 5: Matriz Operacional (Minimização e RBAC)

**Ação:** *Avançar para Slide 5.*

**Roteiro:**
"O terceiro pilar é a aplicação de Minimização de Dados e Segurança, usando a matriz RBAC no próprio Gêmeo Digital.
A navegação espacial adapta o que é renderizado na tela de acordo com o perfil:
- O **Técnico** visualiza as máquinas e alertas em tempo real do seu setor.
- O **Gestor** enxerga a planta inteira com um 'Heatmap', acompanhando projeções financeiras.
- O **Auditor** possui o 'Modo Histórico', para validar a linhagem das ações sem ter o foco no tempo real.
- E o **Admin de TI** enxerga apenas a malha de infraestrutura e saúde dos roteadores, sem acessar dados sensíveis da operação mecânica."

---

### [04:00 - 04:30] SLIDE 6: O Resultado (Gêmeo Digital Governado)

**Ação:** *Avançar para o Slide 6, que agora exibe a interface do Mockup de forma interativa na própria apresentação.*

**Roteiro:**
"Para consolidar esses três pilares na prática, nós trouxemos o resultado visual no último slide: a interface governada do Gêmeo Digital Forzy.
Aqui podemos observar, de forma aplicada:
- As etiquetas laterais de telemetria demonstrando Explicabilidade temporal.
- O pop-up central que justifica o alerta de vibração no motor MOT-EX-01, trazendo rastreabilidade com as badges indicando que o dado de cadastro veio de IA, mas validado por humano.
- E o perfil de acesso no topo, comprovando a aplicação do RBAC.

Assim, entregamos não apenas uma planta tridimensional funcional, mas um dashboard totalmente rastreável, seguro e em conformidade."

---

### [04:30 - 05:00] Encerramento

**Ação:** *Mantenha a tela no Mockup (Slide 6) enquanto finaliza a sua narração no OBS.*

**Roteiro:**
"Com a materialização destes pilares, a plataforma Forzy conclui sua entrega final de Governança em IA e Business Analytics. Provamos que é possível ter um Gêmeo Digital avançado que é, ao mesmo tempo, seguro, explicável e 100% governado. Muito obrigado pela atenção."
