# Requisitos e casos de uso — Caderneta Digital do Coordenador de Turno

**Disciplina:** Engenharia de Software I · ISPTEC 2026/2027
**Grupo:** Mauro Martins, Rossana Bastos, Josemar Nzola · **Product Owner:** Rossana Bastos

Este documento segue os passos do Lab #03 («Requisitos e casos de uso»), aplicados ao projecto do Lab #02:

| Passo | Conteúdo | Secção |
|---|---|---|
| 1 | Leitura e fontes | 1 |
| 2 | Requisitos funcionais | 2 |
| 3 | Requisitos não funcionais | 3 |
| 4 | Regras de negócio | 4 |
| 5 | Actores | 5 |
| 6 | Casos de uso | 6 |
| 7 | Diagrama de casos de uso | 7 |
| 8 | Especificação dos casos de uso principais | 8 |

---

## 1. Passo 1: leitura e fontes

**Problema (resumo).** O coordenador de turno regista alunos, ocorrências, medidas e contactos em cadernos, folhas de cálculo e conversas informais, o que dificulta a organização, a consulta e o acompanhamento. Pretende-se uma aplicação web, responsiva (computador e telemóvel), que centralize esses dados.

**Fontes usadas em «De onde veio»:**

- **Pedidos** do coordenador de turno (os 15 pedidos do enunciado do Lab #02). Todos são tratados neste documento: a secção 6 mostra onde cada um ficou.
- **Cenários** de utilização: C1 (discussão no intervalo, com um professor e um funcionário como testemunhas), C2 (medida cumprida e encarregado contactado) e C3 (resumo de ocorrências por turma, pedido pela direcção).
- **Produto mínimo:** os cinco módulos obrigatórios.
- **Restrições** do enunciado (tecnologias, execução local, dados fictícios).

**Estado:** *Sprint 2* a *Sprint 5* = já implementado no código; *Previsto* = ainda não implementado.

---

## 2. Passo 2: requisitos funcionais

| ID | Requisito funcional | De onde veio | Estado |
|---|---|---|---|
| RF01 | O sistema deve permitir que o utilizador inicie e termine sessão com e-mail e palavra-passe. | Produto mínimo, módulo 1: «autenticação por palavra-passe» | Sprint 2 |
| RF02 | O sistema deve permitir que o coordenador de turno e o administrador registem e alterem dados, e que a direcção apenas os consulte. | Produto mínimo, módulo 1: «acesso por perfil»; pedido «Gerir utilizadores e permissões» | Sprint 2 |
| RF03 | O sistema deve permitir que o coordenador de turno registe e altere turmas, com nome, turno, curso e classe. | Pedido «Gerir turnos, cursos, classes e turmas» | Sprint 2 |
| RF04 | O sistema deve permitir que o coordenador de turno registe e altere alunos, com número, nome e turma. | Pedido «Registar e consultar alunos» | Sprint 2 |
| RF05 | O sistema deve permitir que o coordenador de turno e a direcção pesquisem alunos por nome, número ou turma. | Pedido «Registar e consultar alunos» | Sprint 2 |
| RF06 | O sistema deve permitir que o coordenador de turno registe uma ocorrência, com data, hora, local, tipo e descrição detalhada. | Pedidos «Registar ocorrências escolares» e «Descrever detalhadamente os acontecimentos» | Sprint 3 |
| RF07 | O sistema deve permitir que o coordenador de turno associe a uma ocorrência vários alunos, como envolvidos ou como testemunhas. | Pedido «Associar vários alunos a uma ocorrência»; C1 (três alunos de turmas diferentes) | Sprint 3 |
| RF08 | O sistema deve permitir que o coordenador de turno registe as testemunhas e os intervenientes que não são alunos, com nome e função. | Pedido «Registar testemunhas e intervenientes»; C1 (um professor e um funcionário) | Sprint 3 |
| RF09 | O sistema deve permitir que o coordenador de turno altere uma ocorrência já registada. | Pedido «Registar ocorrências escolares» (corrigir o que foi registado) | Sprint 3 |
| RF10 | O sistema deve permitir que o coordenador de turno e a direcção consultem as ocorrências e as filtrem por aluno, descrição ou turma. | Pedido «Consultar o histórico…»; C3 (ocorrências por turma) | Sprint 3 |
| RF11 | O sistema deve permitir que o coordenador de turno registe uma medida a um aluno envolvido numa ocorrência, com tipo, descrição, data da decisão e prazo. | Pedido «Registar medidas e decisões»; produto mínimo, módulo 4 | Sprint 3 |
| RF12 | O sistema deve permitir que o coordenador de turno acompanhe o cumprimento de uma medida, alterando o seu estado. | Pedido «Acompanhar o cumprimento das medidas»; C2 | Sprint 3 |
| RF13 | O sistema deve permitir que o coordenador de turno e a direcção consultem o histórico de um aluno (ocorrências e medidas). | Pedido «Consultar o histórico individual dos alunos»; produto mínimo, módulo 5 | Sprint 3 |
| RF14 | O sistema deve permitir que o coordenador de turno e a direcção consultem um painel com os totais e as medidas com prazo ultrapassado. | Pedido «Gerar relatórios e indicadores» (parte) | Sprint 2 e 3 |
| RF15 | O sistema deve permitir que o coordenador de turno registe encarregados de educação e os associe aos alunos. | Pedido «Registar e associar encarregados de educação» | Feito (Sprint 4) |
| RF16 | O sistema deve permitir que o coordenador de turno registe os contactos feitos com um encarregado, com data, meio e resumo. | Pedido «Registar contactos com encarregados»; C2 | Feito (Sprint 4) |
| RF17 | O sistema deve permitir que a direcção e o coordenador de turno consultem um resumo das ocorrências por turma. | Pedido «Gerar relatórios e indicadores»; C3 | Feito (Sprint 4) |
| RF18 | O sistema deve permitir que o administrador crie utilizadores e atribua perfis. | Pedido «Gerir utilizadores e permissões» | Previsto |
| RF19 | O sistema deve permitir que o coordenador de turno agende reuniões de acompanhamento, com data, hora, participantes e motivo, e consulte as reuniões agendadas. | Pedido «Agendar reuniões»; contextualização: «a organização de reuniões» | Feito (Sprint 4) |
| RF20 | O sistema deve mostrar ao coordenador de turno lembretes e notificações dos prazos das medidas e das reuniões agendadas. | Pedido «Enviar notificações e lembretes» | Feito (Sprint 5) |

**O que ficou de fora de propósito**, porque acontece fora do sistema: o professor e o funcionário assistirem à discussão, o coordenador telefonar ao encarregado e o aluno cumprir a medida. O que fica no sistema é o **registo** de cada uma destas coisas.

---

## 3. Passo 3: requisitos não funcionais

Cada requisito é **mensurável** e tem a sua família: *De produto*, *Organizacional* ou *Externo*. A coluna «Verificação» diz o que já foi medido ou testado, sem arredondar a nosso favor.

| ID | Requisito não funcional | Família | Verificação |
|---|---|---|---|
| RNF01 | As páginas principais funcionam no computador e no telemóvel: a página não tem barra de deslocamento horizontal num ecrã de 360 px de largura. | De produto (usabilidade) | **Por testar** no telemóvel e no navegador. O CSS é responsivo. |
| RNF02 | As páginas de listagem e de ficha abrem em menos de 3 segundos, com 500 alunos e 300 ocorrências registados. | De produto (desempenho) | **Cumprido no servidor**: 512 alunos, 301 ocorrências, 8 páginas, máximo de 11 ms. Falta medir em rede real e na publicação. |
| RNF03 | O texto tem um contraste mínimo de 4,5:1 com o fundo (WCAG 2.2, nível AA). | De produto (acessibilidade) | **Cumprido**: pior caso de texto 6,76:1. |
| RNF04 | Todos os campos de formulário têm etiqueta e todas as funções podem ser usadas só com o teclado. | De produto (acessibilidade) | Etiquetas **verificadas** em 12/12 páginas. Teclado **por testar** à mão. |
| RNF05 | Cada erro de formulário diz o que corrigir e liga ao campo; o que o utilizador escreveu não se perde. | De produto (usabilidade) | **Testado** automaticamente. |
| RNF06 | As palavras-passe são guardadas apenas com hash, nunca em texto simples. | De produto (segurança) | **Testado** automaticamente. |
| RNF07 | O acesso a cada função é validado no servidor: a direcção que tente registar ou alterar recebe «Acesso não permitido» (código 403). | De produto (segurança) | **Testado** automaticamente. |
| RNF08 | Os formulários recusam pedidos sem o código de protecção (CSRF) e o texto introduzido aparece como texto, e não como código. | De produto (segurança) | **Testado** automaticamente. |
| RNF09 | Os dados registados continuam disponíveis depois de reiniciar a aplicação. | De produto (fiabilidade) | **Por testar** à mão (os dados ficam num ficheiro SQLite). |
| RNF10 | A aplicação executa localmente a partir do repositório, seguindo as instruções do README (Python 3.10 ou superior, Flask, SQLite). | Organizacional | **Verificado** numa pasta limpa. Falta confirmar em todos os computadores do grupo. |
| RNF11 | Todas as alterações ao código entram na `main` por um pedido de integração revisto por outro membro. | Organizacional | Verifica-se no histórico do GitHub. |
| RNF12 | Todos os dados usados em testes, demonstração e publicação são fictícios, como manda a Lei n.º 22/11. | Externo | **Cumprido** nos dados de teste. Depende também do que o grupo introduzir. |

---

## 4. Passo 4: regras de negócio

São regras do **negócio** do coordenador, que existiriam mesmo com cadernos. As regras de validação do sistema (por exemplo, o formato da hora) ficam nos fluxos alternativos dos casos de uso.

A coluna «Origem» é honesta: «Enunciado» quer dizer que vem do texto; «Assumida» quer dizer que o grupo a deduziu e **deve confirmá-la com o coordenador de turno**.

| ID | Regra de negócio | Origem |
|---|---|---|
| RN01 | Cada turma tem um turno, um curso e uma classe. Não há duas turmas iguais (mesmo nome, turno, curso e classe). | Enunciado (pedido sobre turmas) e assumida (unicidade) |
| RN02 | Cada aluno pertence a uma só turma e tem um número que só ele usa. | Assumida |
| RN03 | Uma ocorrência envolve pelo menos um aluno e pode envolver vários, de turmas diferentes. | Enunciado (C1, «Associar vários alunos») |
| RN04 | Numa ocorrência, cada aluno é envolvido ou testemunha, nunca as duas coisas. | Assumida |
| RN05 | As testemunhas e os intervenientes que não são alunos (professores, funcionários) identificam-se pelo nome e pela função. | Enunciado (C1) |
| RN06 | Só se regista uma ocorrência que já aconteceu: a data não pode ser futura. | Assumida |
| RN07 | Uma medida só se aplica a um aluno envolvido na ocorrência, e não a quem só foi testemunha. | Assumida |
| RN08 | A decisão sobre uma medida não pode ser anterior à ocorrência, e o prazo não pode ser anterior à decisão. | Assumida |
| RN09 | Uma medida está «por cumprir», «em cumprimento» ou «cumprida». Quando fica cumprida, regista-se a data de cumprimento. | Enunciado («Acompanhar o cumprimento das medidas») |
| RN10 | Uma medida que passou do prazo sem ser cumprida considera-se em atraso. | Assumida |
| RN11 | O coordenador de turno e o administrador registam e alteram dados; a direcção só consulta. | Assumida (a direcção como utilizadora do sistema é decisão do grupo) |
| RN12 | Não se retira de uma ocorrência um aluno que já tem uma medida nela. | Assumida |
| RN13 | Um encarregado de educação pode ter vários educandos, e um aluno pode ter mais de um encarregado. | Assumida |
| RN14 | Uma reunião tem data, hora, motivo e participantes, e não se agenda numa data que já passou. | Assumida |
| RN15 | O coordenador é avisado antes do prazo de cada medida por cumprir e antes de cada reunião agendada (a antecedência combina-se com o coordenador). | Enunciado (pedido «Enviar notificações e lembretes») e assumida (antecedência) |

---

## 5. Passo 5: actores

| Actor | Tipo | O que quer fazer com o sistema |
|---|---|---|
| Coordenador de Turno | Humano | Registar e alterar turmas, alunos, ocorrências e medidas; acompanhar o cumprimento das medidas; consultar ocorrências, histórico e indicadores. |
| Direcção | Humano | Consultar ocorrências, o histórico dos alunos e os indicadores; consultar o resumo por turma. |
| Administrador | Humano | Criar utilizadores e atribuir perfis (previsto). |
| Tempo | Não humano | Disparar, sozinho e todos os dias, a verificação dos prazos das medidas e das reuniões, para gerar os lembretes (na versão entregue, os lembretes calculam-se ao abrir a página inicial). |

Notas:

- O actor é um **papel**. Na aplicação, quem tem o perfil de administrador pode também fazer tudo o que o coordenador faz.
- **Tempo** é o único actor não humano: é quem faz o sistema agir sozinho, a uma certa hora, nos lembretes. Não há serviço de pagamentos nem outro sistema externo.

**Quem aparece no problema e não é actor** (não usa o sistema; quem o usa é o coordenador):

| Pessoa | Porquê não é actor |
|---|---|
| Aluno | É registado e tem histórico, mas não entra no sistema. |
| Encarregado de educação | É contactado pelo coordenador, que regista o contacto. |
| Professor e funcionário | Aparecem como testemunhas, descritas no registo da ocorrência. |

**A confirmar com o coordenador:** no cenário C3 a direcção *pede ao coordenador* o resumo, o que sugere que quem usa o sistema é o coordenador. Dar acesso à direcção (só de consulta) é uma decisão do grupo.

---

## 6. Passo 6: casos de uso

Cada caso de uso é um objectivo que o actor quer atingir, do princípio ao fim. Entrar no sistema não é caso de uso: é a condição para começar os outros.

| ID | Caso de uso | Actor | Requisitos |
|---|---|---|---|
| UC01 | Registar turma | Coordenador de Turno | RF03, RN01 |
| UC02 | Alterar turma | Coordenador de Turno | RF03, RN01 |
| UC03 | Registar aluno | Coordenador de Turno | RF04, RN02 |
| UC04 | Alterar aluno | Coordenador de Turno | RF04, RN02 |
| UC05 | Pesquisar aluno | Coordenador de Turno, Direcção | RF05 |
| UC06 | Registar ocorrência | Coordenador de Turno | RF06, RF07, RF08, RN03 a RN06, RN11 |
| UC07 | Alterar ocorrência | Coordenador de Turno | RF09, RN12 |
| UC08 | Consultar ocorrências | Coordenador de Turno, Direcção | RF10 |
| UC09 | Registar medida | Coordenador de Turno | RF11, RN07 a RN09, RN11 |
| UC10 | Acompanhar cumprimento da medida | Coordenador de Turno | RF12, RN09 |
| UC11 | Consultar histórico do aluno | Coordenador de Turno, Direcção | RF13 |
| UC12 | Consultar painel de indicadores | Coordenador de Turno, Direcção | RF14, RN10 |
| UC13 | Registar encarregado de educação | Coordenador de Turno | RF15 |
| UC14 | Registar contacto com encarregado | Coordenador de Turno | RF16 |
| UC15 | Consultar resumo de ocorrências por turma | Direcção, Coordenador de Turno | RF17 |
| UC16 | Gerir utilizadores e permissões *(previsto)* | Administrador | RF18 |
| UC17 | Agendar reunião | Coordenador de Turno | RF19, RN14 |
| UC18 | Enviar lembretes e notificações | Tempo (principal); Coordenador de Turno (secundário) | RF20, RN10, RN15 |

O RF01 (iniciar e terminar sessão) e o RF02 (perfis) não geram casos de uso próprios: são a condição para todos os outros, e o RNF07 e o RN11 aplicam-se a todos.

### Expressões rejeitadas

| Expressão rejeitada | Porque não é um caso de uso |
|---|---|
| Iniciar sessão / Terminar sessão | Ninguém entra no sistema só para entrar: é a condição para começar os outros casos de uso. |
| Gerir turmas / Gerir alunos | São demasiado amplos: escondem vários objectivos. Dividimos em «Registar» e «Alterar». |
| Verificar que a data não é futura | É um passo de «Registar ocorrência» (RN06). |
| Associar alunos à ocorrência | É um passo de «Registar ocorrência» (RF07). Sozinho, não dá ao coordenador o que ele queria. |
| Calcular as medidas em atraso | É o sistema a trabalhar por dentro, dentro de «Consultar painel de indicadores». |
| Guardar na base de dados | Diz como o sistema funciona por dentro, e não o objectivo de quem o usa. |

### Cobertura dos 15 pedidos do coordenador

Nenhum pedido foi rejeitado: todos estão tratados.

| N.º | Pedido do coordenador | Requisito | Caso de uso | Estado |
|---|---|---|---|---|
| 1 | Gerir utilizadores e permissões | RF01, RF02 (perfis); RF18 | UC16 | Parcial: perfis feitos, ecrã de utilizadores previsto |
| 2 | Gerir turnos, cursos, classes e turmas | RF03 | UC01, UC02 | Parcial: turno em lista fixa; curso e classe como texto |
| 3 | Registar e consultar alunos | RF04, RF05 | UC03, UC04, UC05 | Feito |
| 4 | Registar e associar encarregados de educação | RF15 | UC13 | Feito (Sprint 4) |
| 5 | Registar ocorrências escolares | RF06, RF09 | UC06, UC07 | Feito |
| 6 | Associar vários alunos a uma ocorrência | RF07 | UC06 | Feito |
| 7 | Descrever detalhadamente os acontecimentos | RF06 | UC06 | Feito |
| 8 | Registar testemunhas e intervenientes | RF08 | UC06 | Feito |
| 9 | Registar medidas e decisões | RF11 | UC09 | Feito |
| 10 | Acompanhar o cumprimento das medidas | RF12 | UC10 | Feito |
| 11 | Registar contactos com encarregados | RF16 | UC14 | Feito (Sprint 4) |
| 12 | Agendar reuniões | RF19 | UC17 | Feito (Sprint 4) |
| 13 | Enviar notificações e lembretes | RF20 | UC18 | Feito (Sprint 5) |
| 14 | Consultar o histórico individual dos alunos | RF13 | UC11 | Feito |
| 15 | Gerar relatórios e indicadores | RF14 (painel); RF17 (por turma) | UC12; UC15 | Feito (painel e resumo por turma) |

**Cenários:** C1, C2 (UC13 e UC14) e C3 (UC15) estão cobertos desde a Sprint 4.

### Ordem dos pedidos (1 a 3 feitos na Sprint 4; 4 na Sprint 5; 5 não desenvolvido)

| Ordem | Pedido | Justificação |
|---|---|---|
| 1 | Encarregados (UC13) e contactos (UC14) | Fecham o cenário C2 e dependem só dos alunos e das medidas já existentes. |
| 2 | Resumo de ocorrências por turma (UC15) | Fecha o cenário C3 e reaproveita os dados já registados. |
| 3 | Agendar reuniões (UC17) | Precisa dos encarregados (UC13), que são os participantes mais comuns. |
| 4 | Lembretes e notificações (UC18) | Precisa dos prazos das medidas (já existem) e das reuniões (UC17). Os lembretes aparecem **dentro da aplicação**: enviar por SMS ou correio exigiria contactos reais, que não podemos usar (Lei n.º 22/11). |
| 5 | Gestão de utilizadores (UC16) | **Não desenvolvido.** Nesta fase os perfis vêm dos dados de demonstração e criar utilizadores pela interface exige cuidados de segurança que não cabiam no prazo. Fica previsto para uma versão futura. |

> Os cinco módulos do produto mínimo estão feitos. Dos pedidos acima, só a gestão de utilizadores não foi desenvolvida até à entrega de 13 de Dezembro; fica registada como prevista, com a justificação da tabela.

---

## 7. Passo 7: diagrama de casos de uso

Ver `diagrama-casos-de-uso.png` (e `.svg`). Os casos de uso a tracejado são os previstos. O actor «Tempo» é não humano.

O diagrama usa só actores, casos de uso, fronteira do sistema e associações. **Não há «include» nem «extend»**: as verificações (como a data da ocorrência ou o aluno envolvido) são passos dentro de cada caso de uso, e não comportamentos partilhados por vários.

---

## 8. Passo 8: especificação dos casos de uso

### Que casos de uso especificamos, e porquê

| Caso de uso | Centro do negócio | Aplica regras | Tem fluxos alternativos | Dados sensíveis ou outros actores | Decisão |
|---|---|---|---|---|---|
| UC06 Registar ocorrência | Sim | Sim (RN03 a RN06) | Sim | Sim (dados disciplinares de alunos) | **Especificar** |
| UC09 Registar medida | Sim | Sim (RN07 a RN09) | Sim | Sim (decisões sobre alunos) | **Especificar** |
| UC10 Acompanhar cumprimento | Em parte | Pouco (RN09) | Poucos | Não | Só descrição breve |
| UC01 a UC05, UC07, UC08, UC11, UC12 | Não | Poucas | Poucos | Não | Só descrição breve |

«Registar ocorrência» é o centro do negócio: sem ele, a caderneta não serve para o que foi pedido. «Registar medida» aplica as regras mais importantes e é o segundo passo do cenário C2. Se fosse preciso especificar um terceiro, seria «Acompanhar cumprimento da medida», que completa o anterior.

### UC06: Registar ocorrência

| Campo | Conteúdo |
|---|---|
| Identificador e nome | UC06: Registar ocorrência |
| Actor principal | Coordenador de Turno |
| Actores secundários | Nenhum. Os alunos, as testemunhas e os intervenientes são descritos no registo, mas não usam o sistema. |
| Descrição breve | O coordenador regista o que aconteceu numa ocorrência escolar, quem esteve envolvido e quem testemunhou. |
| Pré-condições | O coordenador entrou no sistema, com perfil de coordenador ou de administrador (RN11). Existem alunos registados. |
| Fluxo principal | 1. O coordenador indica que quer registar uma ocorrência.<br>2. O sistema pede a data, a hora, o local, o tipo e a descrição detalhada.<br>3. O coordenador indica esses dados.<br>4. O sistema pede os alunos envolvidos e os alunos que foram testemunhas.<br>5. O coordenador escolhe um ou mais alunos envolvidos, de qualquer turma, e os alunos testemunhas, se os houver.<br>6. O sistema pede as outras testemunhas e os intervenientes, com nome e função.<br>7. O coordenador indica-os, se os houver.<br>8. O sistema verifica os dados (RN03, RN04, RN06).<br>9. O sistema regista a ocorrência, associa-a a cada aluno indicado e guarda quem a registou.<br>10. O sistema mostra a ocorrência registada. |
| Fluxos alternativos | 7a. Uma pessoa indicada sem nome ou fora do formato «Nome; Função» (RN05): o sistema não regista, mostra o formato certo e volta ao passo 7.<br>8a. Não há nenhum aluno envolvido (RN03): o sistema não regista, informa que falta pelo menos um aluno envolvido e volta ao passo 5.<br>8b. Um aluno aparece como envolvido e como testemunha (RN04): o sistema não regista, indica o problema e volta ao passo 5.<br>8c. A data é futura (RN06): o sistema não regista, explica que a data não pode ser futura e volta ao passo 3.<br>8d. A hora é inválida ou a descrição tem menos de 10 caracteres: o sistema não regista, diz o que corrigir e volta ao passo 3.<br>Em todos os desvios 7a a 8d, o sistema mantém o que o coordenador já escreveu. |
| Pós-condições | A ocorrência fica registada e associada a todos os alunos indicados. Aparece no histórico de cada um e na lista de ocorrências, com o autor e a data de registo. |
| Regras de negócio | RN03, RN04, RN05, RN06, RN11 |
| Requisitos não funcionais | RNF01, RNF04, RNF05, RNF07, RNF12 |

### UC09: Registar medida

| Campo | Conteúdo |
|---|---|
| Identificador e nome | UC09: Registar medida |
| Actor principal | Coordenador de Turno |
| Actores secundários | Nenhum. O aluno e o encarregado são afectados pela medida, mas não usam o sistema. |
| Descrição breve | O coordenador regista a medida decidida para um aluno envolvido numa ocorrência, para depois acompanhar o seu cumprimento. |
| Pré-condições | O coordenador entrou no sistema, com perfil de coordenador ou de administrador (RN11). A ocorrência está registada e tem pelo menos um aluno envolvido. |
| Fluxo principal | 1. O coordenador indica que quer registar uma medida numa ocorrência.<br>2. O sistema mostra os alunos envolvidos e pede o aluno, o tipo, a descrição, a data da decisão, o prazo e o estado.<br>3. O coordenador indica esses dados.<br>4. O sistema verifica que o aluno é um dos envolvidos (RN07) e que as datas são coerentes (RN08).<br>5. O sistema regista a medida com o estado indicado; se for «cumprida», regista também a data de cumprimento (RN09).<br>6. O sistema mostra a medida na ocorrência e na ficha do aluno. |
| Fluxos alternativos | 3a. O tipo, a descrição (menos de 5 caracteres) ou a data da decisão faltam: o sistema não regista, diz o que falta e volta ao passo 3.<br>4a. O aluno escolhido só foi testemunha (RN07): o sistema não regista, mostra os alunos possíveis e volta ao passo 3.<br>4b. A decisão é anterior à data da ocorrência (RN08): o sistema não regista, explica o motivo e volta ao passo 3.<br>4c. O prazo é anterior à data da decisão (RN08): o sistema não regista, explica o motivo e volta ao passo 3. |
| Pós-condições | A medida fica registada, com o seu estado, e aparece na ocorrência e no histórico do aluno. Se o prazo passar sem a medida ser cumprida, conta como em atraso no painel (RN10). |
| Regras de negócio | RN07, RN08, RN09, RN10, RN11 |
| Requisitos não funcionais | RNF01, RNF04, RNF05, RNF07 |

### Os restantes casos de uso (só descrição breve)

| Caso de uso | Descrição breve |
|---|---|
| UC01 Registar turma | O coordenador cria uma turma, com nome, turno, curso e classe. |
| UC02 Alterar turma | O coordenador corrige os dados de uma turma existente. |
| UC03 Registar aluno | O coordenador regista um aluno, com número, nome e turma. |
| UC04 Alterar aluno | O coordenador corrige os dados de um aluno, incluindo a turma. |
| UC05 Pesquisar aluno | O coordenador ou a direcção encontra um aluno por nome, número ou turma. |
| UC07 Alterar ocorrência | O coordenador corrige uma ocorrência registada, sem retirar um aluno que já tenha medida (RN12). |
| UC08 Consultar ocorrências | O coordenador ou a direcção vê a lista de ocorrências e filtra-a por aluno, descrição ou turma. |
| UC10 Acompanhar cumprimento da medida | O coordenador altera o estado de uma medida (por cumprir, em cumprimento, cumprida). |
| UC11 Consultar histórico do aluno | O coordenador ou a direcção vê as ocorrências e as medidas de um aluno. |
| UC12 Consultar painel de indicadores | O coordenador ou a direcção vê os totais e as medidas com prazo ultrapassado. |

---

## 9. Perguntas para confirmar com o coordenador de turno

1. A direcção usa a aplicação, ou o coordenador gera o resumo e entrega-o? (cenário C3; RN11)
2. As regras assumidas (RN02, RN04, RN06 a RN08, RN10 e RN12) estão certas?
3. Quais são os tipos de ocorrência e de medida usados na escola? (a aplicação tem uma lista inicial)
4. Os turnos da escola são só manhã, tarde e noite?
5. Os lembretes bastam dentro da aplicação, ou o coordenador precisa deles por mensagem? Com que antecedência? (RN15)

---

## 10. Onde está cada coisa no código

| Requisitos | Onde |
|---|---|
| RF01, RF02, RNF06 a RNF08 | `caderneta/auth.py`, `caderneta/__init__.py` |
| RF03 a RF05, RF13, RF14 | `caderneta/escola.py` |
| RF06 a RF10 | `caderneta/ocorrencias.py` |
| RF11, RF12 | `caderneta/medidas.py` |
| RF15, RF16 | `caderneta/encarregados.py` |
| RF17 | `caderneta/resumo.py` |
| RF19, RN14 | `caderneta/reunioes.py` |
| RF20, RN15 | `caderneta/escola.py` (página inicial) e `caderneta/templates/index.html` |
| Modelo de dados | `caderneta/schema.sql` |
| RNF01 a RNF05 | `caderneta/templates/`, `caderneta/static/style.css` |
| Verificação | `tests/` |
