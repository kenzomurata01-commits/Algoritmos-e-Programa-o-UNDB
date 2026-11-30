# 📓 LOGBOOK AFP — Algoritmos e Programação (2026.2)

> **Como usar este arquivo:** copie-o para a raiz do **seu** repositório (ou para `logbook/LOGBOOK.md`) e preencha **direto no GitHub** (botão ✏️ *Edit this file*) ou no VS Code. Ele reúne todos os instrumentos do Protocolo AFP 2026.2 (Logbook Individual — Campos 01 a 04, 06 e 07; Registro de Revisão por Pares — Campo 05; Checkpoint Conceitual; Rubrica de Defesa Técnica).
>
> **Organização:** o Logbook está dividido em **3 grupos de entrega**, cada um com seu prazo. Dentro de cada grupo, os **ciclos de entrega (01 a 12)** continuam os mesmos, com as orientações de preenchimento. Siga a ordem: **Grupo 1 → Grupo 2 → Grupo 3 → Defesa Técnica**.
>
> O `Diario.md` do checklist passa a ser **este arquivo**: o registro de cada ciclo está na seção do ciclo correspondente.

## 📍 Navegação rápida

| Seção | Prazo |
|---|---|
| [👨‍🎓 Identificação](#-identificação) | Hoje |
| [🟢 Grupo 1](#-grupo-1--prazo-segunda-1611-às-23h59) · Registros 01–04, Campos 01 e 02 | **Segunda 16/11, 23h59** |
| [🟠 Grupo 2](#-grupo-2--prazo-sábado-2111-às-23h59) · Registros 05–08, Checkpoint, Campos 03 e 04 | **Sábado 21/11, 23h59** |
| [🔵 Grupo 3](#-grupo-3--prazo-quinta-2611-às-23h59) · Registros 09–12, Campos 05, 06 e 07 | **Quinta 26/11, 23h59** |
| [🏁 Defesa Técnica](#-defesa-técnica--quarta-1811) | **Quarta 18/11** |
| [🆘 Estou atrasado](#-estou-atrasado-no-logbook-e-agora) | — |

---

## 👨‍🎓 Identificação

| Campo | Preencha |
|---|---|
| **Nome do estudante** | Kenzo Fernandes Murata |
| **Curso / Módulo** | Engenharia de Software · 2º período |
| **Unidade curricular** | Algoritmos e Programação — UnDB 2026.2 |
| **Professor** | Rondineli Seba Salomão |
| **App-base do meu CRUD** | IMOBIKENZO — sistema de cadastro e gerenciamento de imóveis em Python, pelo terminal. |
| **Link do meu repositório** | [Algoritmos e Programação UNDB](https://github.com/kenzomurata01-commits/Algoritmos-e-Programa-o-UNDB/tree/master) (privado) |
| **Dupla de revisão (Campo 05)** | Ricardo Santiago |
| **Função neste ciclo** | Autor do IMOBIKENZO · Revisor do projeto de Ricardo Santiago |

---

## Nota sobre o preenchimento

Preenchi o Logbook com atraso em 30/11/2026. Desenvolvi os códigos durante o semestre, mas não fiz os registros semanais. Usei meu histórico do GitHub, os dois códigos e os slides da apresentação para organizar as informações. Também contei com o auxílio do ChatGPT na versão 2.0 e na organização do Logbook. As datas dos ciclos correspondem às aulas. Não anotei todos os feedbacks nem os resultados dos testes.

### Histórico de commits do GitHub

| Data | Mensagem do commit |
|---|---|
| 01/09/2026 | Atividade Variáveis Programação |
| 01/09/2026 | Atividade Fazer Misto Concluída |
| 02/09/2026 | Atividade de Calculo de Média com Maior Nota e Status |
| 21/10/2026 | CRUD fase 1 projeto imobiliário |
| 18/11/2026 | Criar crud_fase_2.py |

[Meu repositório](https://github.com/kenzomurata01-commits/Algoritmos-e-Programa-o-UNDB/tree/master). Na apresentação de 18/11, mostrei os principais desafios do CRUD: códigos duplicados, entradas inválidas e exclusão de imóveis. Não encontrei as perguntas do Checkpoint nem tive acesso ao lote oficial de dados com defeito.

## 🧭 Regras de ouro (leia antes de preencher)

1. **Processo, não resultado.** O Logbook mostra *como você pensou*, não só o que funcionou. Registre erros, desvios e dúvidas reais.
2. **Vocabulário técnico.** Use os termos da área (ex.: "laço de repetição", "validação de entrada", "estrutura de dados"). Respostas genéricas ("aprendi Python") não são aceitas.
3. **Todo registro relevante tem 3 âncoras:** o **objeto de conhecimento** mobilizado + a **justificativa técnica** + a **referência/fonte**. *Decisão sem objeto de conhecimento e sem referência é considerada não rastreável e não conta para a avaliação formativa.*
4. **Coerência entre campos.** O Campo 02 deve ser coerente com o Campo 01. *Incoerência é evidência de autoria externa.* O Campo 07 retoma o Campo 01.
5. **IA é permitida e avaliada (Campo 04).** *Print sem análise crítica = devolução imediata. Reproduzir a IA sem questionamento = reprovado.* Você precisa mostrar o que aceitou **e** o que questionou/descartou, com argumento técnico.
6. **O histórico do Git é a sua evidência.** Faça commits pequenos e frequentes. Nunca reescreva o histórico (`force push`) do arquivo do Logbook.
7. **Campo 01 e Checkpoint são "sem consulta".** Preencha em um bloco contínuo, sem internet, sem material e sem colegas, no tempo indicado (Campo 01: durante o laboratório; Checkpoint: 20 min). Depois **não edite** esses campos — se perceber um erro, corrija em um campo posterior (Campo 03 ou 07), explicando.
8. **Os prazos dos grupos (16/11, 21/11 e 26/11, às 23h59)** valem para o commit no GitHub. O horário do commit é o registro oficial.

### ✅ Padrão de commit do Logbook

```text
docs(logbook): campo 01 — ciclo 02
docs(logbook): registro do ciclo 05
docs(logbook): campo 05 — revisão do CRUD de <colega>
```

---

## 🗓️ Calendário de entregas e Defesa

Os grupos têm **5 dias entre um prazo e outro**. O horário do commit no GitHub é o registro oficial.

| Grupo | Janela de preenchimento | **Prazo** | O que entregar |
|:--:|---|---|---|
| **1** | Qua 11/11 → seg 16/11 | **Segunda 16/11, 23h59** | Identificação · Registros dos Ciclos 01 a 04 · Campo 01 · Campo 02 |
| **2** | Seg 16/11 → sáb 21/11 | **Sábado 21/11, 23h59** | Registros dos Ciclos 05 a 08 · Checkpoint Conceitual · Campo 03 · Campo 04 |
| **3** | Sáb 21/11 → qui 26/11 | **Quinta 26/11, 23h59** | Registros dos Ciclos 09 a 12 · Campo 05 (2 revisões) · Campo 06 · Campo 07 |
| 🏁 | — | **Quarta 18/11** | **Defesa Técnica individual** (Rubrica) |

### Linha do tempo

| Data | Evento |
|---|---|
| Qua 11/11 | **Hoje:** começa o Grupo 1 |
| Seg 16/11 | ✅ Prazo do **Grupo 1** |
| **Qua 18/11** | 🏁 **Defesa Técnica** |
| Sáb 21/11 | ✅ Prazo do **Grupo 2** |
| Qua 25/11 | Avaliação P2 |
| Qui 26/11 | ✅ Prazo do **Grupo 3** |
| Qua 02/12 | Avaliação Substitutiva |
| Qua 09/12 | Avaliação Final |

> ⚠️ **Atenção:** a Defesa Técnica (18/11) acontece **antes** dos prazos dos Grupos 2 e 3. Na defesa você será arguido sobre **o que já estiver registrado e commitado**. Veja a seção [Defesa Técnica](#-defesa-técnica--quarta-1811) para saber o que priorizar até 18/11.

### Ciclos de entrega por grupo

| Ciclo | Data da aula | Tema do ciclo | Grupo | O que preencher |
|:--:|:--:|---|:--:|---|
| 01 | 12/08 | Preparação do laboratório e escolha do projeto | **1** | Registro do Ciclo |
| 02 | 19/08 | Variáveis, tipos de dados, entrada/saída | **1** | Registro + **Campo 01** + **Campo 02** |
| 03 | 26/08 | Operadores, fluxogramas, paradigmas | **1** (registro) · **2** (campos) | Registro (G1) · **Checkpoint**, **Campo 03**, **Campo 04** (G2) |
| 04 | 02/09 | Condicionais: `if`, `elif`, `else` | **1** | Registro do Ciclo |
| 05 | 09/09 | Condicionais aninhadas e operadores lógicos | **2** | Registro do Ciclo |
| 06 | 30/09 | Repetição: `for`, `while`, `break`, `continue` | **2** | Registro do Ciclo (inclui devolutiva da P1) |
| 07 | 07/10 | Listas: armazenamento e iteração | **2** | Registro do Ciclo |
| 08 | 14/10 | Busca e introdução a dicionários/matrizes | **2** | Registro do Ciclo |
| 09 | 21/10 | Atualização e exclusão: CRUD completo | **3** | Registro + **Campo 05** (revisão nº 1) |
| 10 | 28/10 | Modularização: funções | **3** | Registro do Ciclo |
| 11 | 04/11 | Recursividade | **3** | Registro + **Campo 06** |
| 12 | 11/11 | Refatoração e qualidade de código | **3** | Registro + **Campo 05** (revisão nº 2) + **Campo 07** |

---

## 📊 Painel de acompanhamento

Atualize a cada commit (troque ⬜ por ✅). Preenchi os registros em 30/11. Ainda falta publicar o Logbook no GitHub.

| Grupo | Item | Prazo | Preenchido | Commit |
|:--:|---|---|:--:|:--:|
| 1 | Identificação | 16/11 | ✅ | Pendente |
| 1 | Registros dos Ciclos 01, 02, 03 e 04 | 16/11 | ✅ | Pendente |
| 1 | Campo 01 — Instrumento de entrada | 16/11 | Parcial — diagnóstico tardio | Pendente |
| 1 | Campo 02 — Aprofundamento | 16/11 | Parcial — 2ª referência sem título | Pendente |
| 2 | Registros dos Ciclos 05, 06, 07 e 08 | 21/11 | ✅ | Pendente |
| 2 | Checkpoint Conceitual | 21/11 | Pendente | Pendente |
| 2 | Campo 03 — Execução e desvios | 21/11 | ✅ | Pendente |
| 2 | Campo 04 — Interação com IA | 21/11 | ✅ | Pendente |
| 3 | Registros dos Ciclos 09, 10, 11 e 12 | 26/11 | ✅ | Pendente |
| 3 | Campo 05 — Revisão por pares nº 1 e nº 2 | 26/11 | Parcial — 1 revisão por leitura do código | Pendente |
| 3 | Campo 06 — Próximos passos | 26/11 | ✅ | Pendente |
| 3 | Campo 07 — Evolução conceitual | 26/11 | ✅ | Pendente |
| 🏁 | Defesa Técnica | 18/11 | ✅ Apresentada | — |

---

## ❓ A questão-problema da AFP

**Título:** *O sistema em produção: diagnosticando as falhas do CRUD que você mesmo construiu.*

> **Enunciado completo (Apêndice A):** _professor(a): cole aqui o enunciado e os anexos liberados conforme o cronograma._

A questão-problema é **a mesma durante todo o semestre**: ela se aplica ao **seu** CRUD, que cresce a cada ciclo. Os **dados com defeito** do seu app chegam em um **lote cumulativo único** e vão expondo problemas diferentes conforme sua estrutura evolui. Seu trabalho é diagnosticar, ajustar o CRUD para tratar cada falha e **registrar o raciocínio** neste Logbook.

---

# 🔁 REGISTRO DO CICLO — modelo (copie em cada ciclo)

Cada ciclo tem sua própria seção abaixo, já com o modelo. Se precisar de espaço extra, acrescente linhas.

```markdown
### Registro do Ciclo NN — DD/MM
1. **Desafio do ciclo (em 1 frase):**
2. **O que implementei (commits / arquivos / links):**
3. **Objeto(s) de conhecimento mobilizado(s) (vocabulário técnico):**
4. **Desvio ou erro encontrado + causa técnica:**
5. **Decisão de ajuste + fonte (livro, doc, vídeo, colega, IA):**
6. **Feedback recebido (professor/colega) e o que mudei por causa dele:**
7. **Próximo passo:**
```

**Como preencher bem:** escreva como se explicasse a um colega que não esteve na aula. O item 3 e o item 5 são os mais importantes: eles ligam o que você fez ao **conteúdo** e à **fonte**.

| ❌ Fraco | ✅ Forte |
|---|---|
| "Aprendi a usar `if`." | "Usei estrutura condicional aninhada para validar a idade antes de cadastrar. Meu erro foi comparar `str` com `int` (resultado de `input()`); corrigi com `int()` (Pense em Python, cap. 2)." |
| "Deu erro e consertei." | "O programa quebrou com `ZeroDivisionError` ao calcular a média de um item sem avaliações. Causa: divisão por `len(lista)` com lista vazia. Ajuste: testar `if len(lista) > 0`." |

---

# 🟢 GRUPO 1 — prazo segunda 16/11 às 23h59

> **Janela:** quarta 11/11 → segunda 16/11. **O que entregar:** Identificação · Registros dos Ciclos 01, 02, 03 e 04 · Campo 01 · Campo 02.
>
> **Sugestão de ordem:** (1) Identificação → (2) **Campo 01 primeiro, sem consulta** → (3) Registros dos Ciclos 01 a 04 → (4) Campo 02, com pesquisa.

**Checklist do Grupo 1**
- [x] Identificação preenchida (app-base, link do repositório, dupla de revisão)
- [ ] Campo 01: 3 objetos de conhecimento, 3 lacunas, hipótese de até 5 linhas
- [x] Registros dos Ciclos 01, 02, 03 e 04 com os 7 itens
- [ ] Campo 02: 2 referências com contribuição, hipótese revisada, 3 recursos
- [ ] Commits no GitHub e painel atualizado

## 🟢 CICLO 01 — 12/08 — Preparação do laboratório e escolha do projeto

<details>
<summary>📘 Orientações do Ciclo 01</summary>

- **Hoje não há Campo do Protocolo.** O foco é preparar o ambiente: criar o repositório, configurar o VS Code e escolher o **app-base** do seu CRUD (e, portanto, o *schema* dos seus dados).
- Preencha a **Identificação** (no início deste arquivo) e o **Registro do Ciclo 01**.
- No item 3, registre **o que você já sabia** e o que era novo (Git, GitHub, VS Code). Isso será útil para o Campo 07.
- No item 4, registre qualquer problema de instalação ou configuração e como o resolveu — isso conta como desvio.
- Faça o primeiro commit: `docs(logbook): registro do ciclo 01`.
</details>

#### Registro do Ciclo 01 — 12/08
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Escolher o tema do projeto e organizar o ambiente de desenvolvimento.
2. **O que implementei (commits / arquivos / links):** Escolhi um CRUD imobiliário em Python, usando VS Code, Git e GitHub. Não tenho commit específico de 12/08. O primeiro registro visível no histórico é de 01/09.
3. **Objeto(s) de conhecimento mobilizado(s):** Algoritmos, ambiente de desenvolvimento, arquivos `.py` e versionamento com Git/GitHub.
4. **Desvio ou erro encontrado + causa técnica:** Não anotei problemas de configuração nem as datas em que configurei cada ferramenta.
5. **Decisão de ajuste + fonte:** Escolhi um sistema de imóveis por ser um contexto que conheço. Assim, pude definir campos como código, tipo, endereço e preço. Fonte: projeto IMOBIKENZO e slides (páginas 1 e 7).
6. **Feedback recebido e o que mudei:** Não anotei o feedback dessa aula.
7. **Próximo passo:** Começar a trabalhar com as variáveis e os dados do cadastro.

## 🟢 CICLO 02 — 19/08 — Variáveis, tipos de dados e entrada/saída

<details>
<summary>📘 Orientações do Ciclo 02 — Campo 01 (sem consulta) e Campo 02 (pesquisa)</summary>

**Campo 01 — Instrumento de entrada** · *sem consulta · faça primeiro*
- Preencha **antes de tudo**, em um bloco contínuo de cerca de 15 minutos, sem internet, sem material, sem IA e sem colegas, depois de conhecer a questão-problema e a primeira amostra de dados do seu app. Depois do Campo 01 você pode consultar o que quiser.
- **1a.** Liste pelo menos **3 objetos de conhecimento** que você acha que precisa dominar para resolver o problema. Use o vocabulário técnico da área. *Não precisa acertar tudo — o Campo 07 vai mostrar o quanto você evoluiu.*
- **1b.** Liste pelo menos **3 lacunas**: o que você **não sabe** e precisa descobrir, com precisão (ruim: "não sei programar"; bom: "não sei como validar a entrada para impedir que o usuário digite texto onde espero número").
- **1c.** Escreva sua **hipótese inicial** em até 5 linhas: o que você acha que está causando as falhas do CRUD e por quê.
- Faça o commit **logo ao terminar**. Depois, **não edite** o Campo 01.

**Campo 02 — Aprofundamento** · *AV Qualis · segunda 16/11, 23h59*
- Preencha **depois do Campo 01, com pesquisa real**, e seja coerente com ele.
- **2a.** Pelo menos **2 referências** (livro, documentação, vídeo, artigo), cada uma com a **contribuição** concreta para a sua solução. Não basta listar o título.
- **2b.** **Hipótese revisada:** o que mudou em relação ao Campo 01 e **por quê**. Se não mudou nada, explique por que a pesquisa confirmou a hipótese.
- **2c.** **Dimensionamento inicial de recursos** (mínimo 3 itens), com quantidade estimada e justificativa técnica. Exemplos de recursos no seu contexto: horas de estudo, número de casos de teste, módulos/arquivos do projeto, dados de teste, bibliotecas.
</details>

### 🧩 CAMPO 01 — Instrumento de entrada

*Grupo 1 | Prazo segunda 16/11, 23h59 | SEM CONSULTA*

*Preenchido com atraso em 30/11/2026. Respondi com base no que sei hoje e organizei as respostas com ajuda de IA. Não fiz o diagnóstico de 15 minutos sem consulta.*

**1a. Objetos de conhecimento identificados:**
1. Variáveis.
2. Laços de repetição.
3. Estruturas condicionais.
4. Listas e suas operações (`pop`, `remove`, `enumerate`).

**1b. Lacunas — o que não sei e preciso descobrir:**
1. Estruturar um código grande depois de declarar as variáveis.
2. Usar funções com `def`.
3. Entender melhor algumas operações com listas.

**1c. Hipótese inicial em até 5 linhas:**

> Eu acho que até agora ele tá bom. Eu acho que, na verdade, falta implementar a coisa nele, tipo o banco de dados e tudo mais e fazer ele realmente funcionar.

Preciso confirmar com o professor como fica o preenchimento tardio.

### 🧩 CAMPO 02 — Aprofundamento pós-aula

*AV Qualis — Grupo 1 | Segunda 16/11, 23h59*

*Preenchimento tardio em 30/11/2026.*

**2a. Aprofundamento dos objetos de conhecimento:**
- **Referência 1:** Curso em Vídeo — Python, Gustavo Guanabara. **Contribuição:** ajudou a praticar variáveis, condicionais, repetições e listas.
- **Referência 2:** vídeos de Python que acompanhei no YouTube e Instagram. **Contribuição:** ajudaram a entender e revisar a lógica de programação e o uso de listas. Não anotei os títulos nem os links dos vídeos.

**2b. Hipótese revisada — o que mudou em relação ao Campo 01 e por quê:**

> Depois das aulas e dos estudos, consegui entender melhor como estruturar o código e trabalhar com listas e suas operações. Além de um banco de dados, percebi que o sistema precisa organizar bem os dados e validar o que o usuário digita. As listas permitem lidar com mais de um imóvel, mas ainda não guardam os dados depois que o programa fecha.

**2c. Dimensionamento inicial de recursos (estimativa feita em 30/11):**

| RECURSO / MATERIAL / INSUMO | QUANTIDADE ESTIMADA | JUSTIFICATIVA TÉCNICA |
|---|---|---|
| Horas de estudo | 10 horas | Praticar os fundamentos e a manipulação de listas. |
| Arquivos Python | 2 | Manter uma versão inicial e outra com listas. |
| Casos de teste | 15 | Conferir cadastro, busca, edição, exclusão e entradas inválidas. |
| Repositório GitHub | 1 | Guardar as versões e os commits do projeto. |
| VS Code | 1 instalação | Escrever e executar os códigos Python. |

#### Registro do Ciclo 02 — 19/08
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Aprender a representar e receber as informações de um imóvel.
2. **O que implementei (commits / arquivos / links):** Commit de 01/09: Atividade Variáveis Programação. No `CRUD_fase_1.py` (21/10) usei variáveis para os campos do imóvel e entrada pelo terminal.
3. **Objeto(s) de conhecimento mobilizado(s):** Variáveis, atribuição, `str`, `int`, `float`, `bool`, `input()` e `print()`.
4. **Desvio ou erro encontrado + causa técnica:** Tive dificuldade para organizar tantas variáveis em um código grande. Também percebi que `int()` e `float()` podem gerar erros quando o usuário digita um valor inválido.
5. **Decisão de ajuste + fonte:** Usar texto para informações como CEP e endereço, números para preço e quantidade de quartos e uma variável booleana para indicar se há cadastro. Fonte: CRUD 1.0 e estudos de Python no Curso em Vídeo.
6. **Feedback recebido e o que mudei:** Não anotei o feedback desse ciclo.
7. **Próximo passo:** Usar operadores e condicionais para conferir os dados recebidos.

## 🟢 CICLO 03 — 26/08 — Operadores, fluxogramas e paradigmas

<details>
<summary>📘 Orientações do Ciclo 03 — Registro (Grupo 1)</summary>

- Neste grupo você preenche **apenas o Registro do Ciclo 03**. O **Checkpoint Conceitual** e os **Campos 03 e 04** deste ciclo estão no **Grupo 2**.
- Item 3: nomeie os **operadores** (aritméticos, relacionais, lógicos) e os **tipos** que usou. Se montou fluxogramas, cite o que o fluxograma ajudou a perceber.
- Item 4: registre erros de precedência de operadores, divisão por zero ou confusão entre `=` e `==`, com a causa técnica.
</details>

#### Registro do Ciclo 03 — 26/08
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Entender os operadores e organizar a sequência das operações.
2. **O que implementei (commits / arquivos / links):** Commits Atividade Fazer Misto Concluída (01/09) e Atividade de Calculo de Média com Maior Nota e Status (02/09). Não anotei quais operadores usei nessas atividades. No CRUD, usei operadores para comparar valores e controlar as opções.
3. **Objeto(s) de conhecimento mobilizado(s):** Operadores relacionais (`==`, `!=`, `>`, `<`), atribuição e programação estruturada. Não tenho fluxograma registrado.
4. **Desvio ou erro encontrado + causa técnica:** Não lembro de um erro específico dessa aula. No CRUD 1.0, percebi que tipos incompatíveis podem causar erros nas comparações e conversões.
5. **Decisão de ajuste + fonte:** Usar comparações numéricas após converter a entrada quando necessário e organizar as operações em uma sequência de decisões. Fonte: CRUD 1.0 e Curso em Vídeo.
6. **Feedback recebido e o que mudei:** Não anotei o feedback desse ciclo.
7. **Próximo passo:** Aplicar condicionais ao menu e às regras do cadastro.

## 🟢 CICLO 04 — 02/09 — Estruturas condicionais: `if`, `elif`, `else`

<details>
<summary>📘 Orientações do Ciclo 04</summary>

- **Sem Campo do Protocolo hoje.** Preencha o Registro do Ciclo 04.
- Conecte **cada condicional** do seu CRUD a uma **regra de negócio** (ex.: "preço não pode ser negativo").
- Se já recebeu o lote de dados com defeito, procure **qual registro quebra qual condição** e registre o item 4 com a **causa técnica** (ex.: valor `None`, texto vazio, número negativo, divisão por zero).
- No item 5, cite a fonte da decisão: livro (*Pense em Python*), documentação ou exercício que você resolveu.
- Compare com o **Campo 02**: o desvio de hoje já estava previsto no seu dimensionamento?
</details>

#### Registro do Ciclo 04 — 02/09
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Controlar as opções do menu e validar os dados do imóvel.
2. **O que implementei (commits / arquivos / links):** Commit de 02/09: Atividade de Calculo de Média com Maior Nota e Status. Usei condicionais no CRUD 1.0, publicado em 21/10.
3. **Objeto(s) de conhecimento mobilizado(s):** Estruturas `if`, `elif` e `else`, operadores relacionais e regras de validação.
4. **Desvio ou erro encontrado + causa técnica:** A versão 1.0 faz conversões diretas de entradas numéricas. Um texto no lugar de um número pode interromper o programa. Não tenho registro de testes com o lote oficial.
5. **Decisão de ajuste + fonte:** Usar condicionais para permitir apenas opções válidas e exigir código e preço positivos. Na versão 2.0, acrescentei validações e tratamento de exceções para o preço. Fonte: comparação dos CRUDs e slides (página 6).
6. **Feedback recebido e o que mudei:** Não anotei o feedback desse ciclo.
7. **Próximo passo:** Combinar condições para validar situações com mais de uma regra.

---

# 🟠 GRUPO 2 — prazo sábado 21/11 às 23h59

> **Janela:** segunda 16/11 → sábado 21/11. **O que entregar:** Registros dos Ciclos 05, 06, 07 e 08 · Checkpoint Conceitual · Campo 03 · Campo 04.
>
> ⚠️ O prazo cai num **sábado**: planeje terminar na sexta. Os campos do Ciclo 03 (Checkpoint, 03 e 04) aparecem **primeiro**, porque são a base da investigação.

**Checklist do Grupo 2**
- [ ] Checkpoint Conceitual feito conforme orientação do professor (20 min, sem consulta)
- [x] Campo 03: 2 achados com objeto, 1 desvio com causa técnica, 1 decisão com fonte
- [x] Campo 04: ferramenta, pergunta íntegra, resumo, o que aceitei e o que questionei
- [ ] Registros dos Ciclos 05, 06, 07 e 08 com os 7 itens (preenchidos; falta a devolutiva da P1)
- [ ] Commits no GitHub e painel atualizado

## 🟠 CICLO 03 (campos) — 26/08 — Checkpoint, Campo 03 e Campo 04

<details>
<summary>📘 Orientações — Checkpoint, Campo 03 e Campo 04 (referentes ao Ciclo 03)</summary>

**Checkpoint Conceitual** · *20 min · sem consulta · conforme orientação do professor*
- Verifica o **seu domínio individual** do conteúdo — não avalia a sua solução. São **3 questões dissertativas**. Quem investiu por conta própria responde com segurança.
- Respostas **genéricas, sem ancoragem técnica, não são aceitas**. Defina o objeto **e** relacione-o ao problema do seu CRUD, explicitando as implicações.
- Critérios: *precisão conceitual*, *relação conteúdo-problema*, *qualidade do raciocínio*.
- Se for insatisfatório, você recebe **feedback escrito em até 48h** e deve ajustar a investigação antes da avaliação somativa.
- Se o professor aplicar o Checkpoint via GitHub, use o arquivo abaixo **só durante os 20 minutos**, com um único commit ao final.

**Campo 03 — Execução e desvios** · *sábado 21/11, 23h59*
- **3a.** Pelo menos **2 achados** que mudaram sua compreensão do problema, cada um com o **objeto de conhecimento** associado.
- **3b.** Pelo menos **1 desvio** em relação ao Campo 02 (o que você planejou e não aconteceu) e a **causa técnica** — não vale "falta de tempo".
- **3c.** Pelo menos **1 decisão de ajuste**, com justificativa e **fonte**, e o objeto de conhecimento mobilizado.

**Campo 04 — Interação com IA** · *sábado 21/11, 23h59 · obrigatório e avaliado*
- Registre **pelo menos uma** interação real com uma IA sobre o seu CRUD.
- **4b.** Transcreva a pergunta **na íntegra** (copie e cole).
- **4c.** Resuma a resposta em **um parágrafo** com as suas palavras.
- **4d.** O que você **aceitou**, ligando ao objeto de conhecimento.
- **4e.** O que você **questionou ou descartou**, com **argumento técnico ou fonte** (teste, documentação, livro). Dica: **rode o código** que a IA sugeriu antes de decidir.
- **Print sem análise crítica = devolução imediata.** Se você aceitou tudo, volte e procure o que verificar.
</details>

### 🧩 CHECKPOINT CONCEITUAL INDIVIDUAL

*20 minutos · sem consulta a qualquer fonte, material ou colega · conforme orientação do professor.*

| | |
|---|---|
| **Nome do estudante** | Kenzo Fernandes Murata |
| **Data de realização** | Não realizado; registro da pendência em 30/11/2026 |
| **Unidade curricular** | Algoritmos e Programação |
| **Professor(a)** | Rondineli Seba Salomão |

Não consegui encontrar as três perguntas do Checkpoint Conceitual. Conversei com alguns colegas da turma e eles também disseram que não conseguiram encontrar as perguntas.

**QUESTÃO 1** — Não localizada.

**RESPOSTA:** Pendente.

**QUESTÃO 2** — Não localizada.

**RESPOSTA:** Pendente.

**QUESTÃO 3** — Não localizada.

**RESPOSTA:** Pendente.

<details>
<summary>🔒 Uso do professor — critérios de avaliação do Checkpoint</summary>

| CRITÉRIO | SATISFATÓRIO | INSATISFATÓRIO |
|---|---|---|
| **Precisão conceitual** | Domínio do objeto de conhecimento, com vocabulário técnico adequado e sem erros conceituais relevantes. | Resposta vaga, com erros conceituais ou sem ancoragem nos objetos de conhecimento do componente. |
| **Relação conteúdo-problema** | Conecta o objeto de conhecimento ao problema trabalhado na AFP. | Responde o objeto de forma isolada, sem relação com o problema do ciclo. |
| **Qualidade do raciocínio** | Raciocínio técnico articulado: relaciona o objeto ao problema e explicita implicações para a investigação. | Apenas define o objeto, sem articular raciocínio ou relação com o problema investigado. |

**RESULTADO:** ☐ Satisfatório ☐ Insatisfatório
**AÇÃO DO PROFESSOR:** Checkpoint insatisfatório gera feedback escrito individualizado até 48h — o aluno ajusta a investigação antes da avaliação somativa.
</details>

### 🧩 CAMPO 03 — Execução e desvios

*AV Qualis — Grupo 2 | Sábado 21/11, 23h59*

*Preenchimento tardio em 30/11/2026.*

**3a. O que descobri que mudou minha compreensão do problema:**
1. Na versão 1.0, o uso de variáveis individuais limitava o sistema a um imóvel por vez. Com listas, passei a ter vários imóveis cadastrados. **Objeto de conhecimento:** variáveis e estruturas de dados.
2. Entradas de tipos incompatíveis podem interromper o programa. Na versão 2.0, acrescentei validações e tratamento de erro na conversão do preço. **Objeto de conhecimento:** tipos de dados, condicionais e tratamento de exceções.
3. Os índices ajudam a localizar e excluir registros da lista. **Objeto de conhecimento:** listas e laços de repetição.

**3b. Desvio em relação ao Campo 02:**
- **Desvio:** Mesmo com o cadastro de vários imóveis, ainda falta salvar os dados de forma permanente. Também não tenho anotados os resultados dos 15 testes previstos.
- **Causa técnica:** Os imóveis ficam na lista enquanto o programa está aberto. Como ainda não uso arquivo ou banco de dados, as informações são perdidas ao fechar o programa. Também não implementei testes automatizados.

**3c. Decisão de ajuste com justificativa e fonte:**
- **Decisão:** utilizar uma lista de imóveis em vez de variáveis para um único cadastro. Usar `append()` para adicionar, `enumerate()` para identificar a posição e `pop()` para excluir. Assim, o CRUD pode lidar com vários imóveis durante a execução.
- **Fonte:** comparação das versões do IMOBIKENZO, estudos de Python e slides (páginas 3, 4 e 9).

**Objeto de conhecimento mobilizado:** estruturas de dados, métodos de listas e laços de repetição.

### 🧩 CAMPO 04 — Interação com IA

*AV Qualis — Grupo 2 | Sábado 21/11, 23h59 | OBRIGATÓRIO*

*Preenchimento tardio em 30/11/2026.*

**4a. Ferramenta:** ChatGPT. **Data:** 30/11/2026.

**4b. Pergunta formulada (transcrita integralmente):**

> Porque utilizar enumerate na busca de um imóvel?

**4c. Resposta da IA (resumo):**

> O `enumerate()` permite percorrer uma lista e obter ao mesmo tempo a posição e o elemento. No meu CRUD, isso é útil para encontrar o imóvel pelo código e excluir pela posição com `pop()`, sem precisar de um contador manual.

**4d. O que aceitei — com referência ao objeto de conhecimento:**

> A explicação de como `enumerate()` e `pop()` funcionam juntos ajuda a entender a exclusão do imóvel correto. O código da versão 2.0 e a última página dos slides mostram essa lógica. Os objetos de conhecimento são listas, índices, laços de repetição e funções embutidas.

**4e. O que questionei ou descartei — com argumento técnico ou fonte:**

> Percebi que não preciso usar `enumerate()` em toda busca. Se eu só quiser consultar um imóvel pelo código, posso usar um `for` comum. Na exclusão, o índice ajuda a usar o `pop()`. Cheguei a essa conclusão lendo o código, sem executar testes nesta revisão.

Também usei o ChatGPT em 18/11 para pedir uma versão 2.0 a partir do meu primeiro CRUD e entender as mudanças. Na conversa, perguntei: “Manteve mesmo método que fiz no primeiro ?”. Queria manter a lógica que já conhecia e entender melhor as operações com listas. Usei IA também para organizar o Logbook.

## 🟠 CICLO 05 — 09/09 — Condicionais aninhadas e operadores lógicos

<details>
<summary>📘 Orientações do Ciclo 05</summary>

- **Sem Campo do Protocolo hoje.** Preencha o Registro do Ciclo 05.
- Registre **qual combinação de condições** (`and`, `or`, `not`) você precisou e **por que** uma condicional aninhada ou um operador lógico foi a melhor escolha.
- Descreva **pelo menos um caso de teste** que você usou para provar a lógica (entrada → resultado esperado → resultado obtido).
- **Atenção à P1 (23/09):** reveja o Logbook até aqui. Complete itens em branco e confirme se os commits estão em dia.
- Na semana de 16/09 (Nivelamento / Peer Instruction), reserve 10 minutos para atualizar este arquivo.
</details>

#### Registro do Ciclo 05 — 09/09
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Combinar condições para impedir entradas fora dos limites do cadastro.
2. **O que implementei (commits / arquivos / links):** Não tenho commit em 09/09. Nos dois CRUDs, usei condições para validar opções do menu, disponibilidade e valores positivos.
3. **Objeto(s) de conhecimento mobilizado(s):** Condicionais aninhadas, operadores lógicos e relacionais, validação de entradas.
4. **Desvio ou erro encontrado + causa técnica:** No CRUD 1.0, uma entrada incompatível com o tipo numérico pode interromper a execução. Não tenho um teste dessa aula registrado.
5. **Decisão de ajuste + fonte:** Conferir as condições antes de permitir o avanço do cadastro. Exemplo de teste que ainda posso fazer: digitar o preço `-100`. O esperado é que o programa peça outro valor. Não executei esse teste nesta revisão. Fonte: regras do CRUD e slides (página 6).
6. **Feedback recebido e o que mudei:** Não anotei o feedback desse ciclo.
7. **Próximo passo:** Usar laços de repetição para pedir novamente um dado inválido.

## 🟠 CICLO 06 — 30/09 — Devolutiva da P1 + repetição: `for`, `while`, `break`, `continue`

<details>
<summary>📘 Orientações do Ciclo 06</summary>

- **Sem Campo do Protocolo hoje.** Preencha o Registro do Ciclo 06.
- Use o item 6 para registrar a **devolutiva da P1**: o que errou e **qual conceito** estava faltando. Esses erros alimentam o **Campo 07c** (conceitos corrigidos). *Anote já, para não esquecer.*
- Registre **por que escolheu `for` ou `while`** em cada laço do seu CRUD (cadastro em lote, listagem, menu).
- Item 4: se um laço ficou infinito ou pulou itens, descreva a **causa técnica** (condição de parada, incremento, `break` fora de lugar).
</details>

#### Registro do Ciclo 06 — 30/09
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Manter o menu ativo até o usuário decidir sair e percorrer registros quando necessário.
2. **O que implementei (commits / arquivos / links):** Não tenho commit em 30/09. O CRUD 1.0 (21/10) mantém o menu com `while`; o CRUD 2.0 (18/11) usa também `for` para percorrer a lista de imóveis.
3. **Objeto(s) de conhecimento mobilizado(s):** Laços `while` e `for`, condições de parada, `break` e `continue`.
4. **Desvio ou erro encontrado + causa técnica:** Não tenho registro de loop infinito nessa aula. Na versão 1.0, o menu permite um único imóvel; a repetição sozinha não resolve o armazenamento de vários registros.
5. **Decisão de ajuste + fonte:** Usar `while` para o menu e repetição de entradas, e `for` para procurar ou listar os imóveis na versão 2.0. Usar `break` ao encontrar um registro quando não é necessário continuar. Fonte: os dois CRUDs e slides (página 9).
6. **Feedback recebido (inclui devolutiva da P1) e o que mudei:** Não anotei a devolutiva da P1 e não lembro de um erro específico apontado pelo professor.
7. **Próximo passo:** Aprender a armazenar os imóveis em uma lista.

## 🟠 CICLO 07 — 07/10 — Listas: armazenamento e iteração

<details>
<summary>📘 Orientações do Ciclo 07</summary>

- **Sem Campo do Protocolo hoje.** Preencha o Registro do Ciclo 07.
- Justifique **por que seus dados cabem em uma lista** e como você os percorre (iteração).
- Item 4: erros típicos — índice fora do intervalo, alterar a lista enquanto percorre, confundir cópia com referência. Registre qual deles aconteceu e a causa técnica.
- Item 3: nomeie as **operações de lista** que usou (adicionar, remover, ordenar, fatiar…).
</details>

#### Registro do Ciclo 07 — 07/10
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Passar de um único imóvel cadastrado para vários registros.
2. **O que implementei (commits / arquivos / links):** Não tenho commit em 07/10. As listas aparecem na versão 2.0, no commit de 18/11 (`crud_fase_2.py`). A versão 1.0 foi feita sem listas, conforme a proposta da primeira fase.
3. **Objeto(s) de conhecimento mobilizado(s):** Listas, listas de registros, índices, `append()`, `pop()` e iteração.
4. **Desvio ou erro encontrado + causa técnica:** Na versão 1.0 as variáveis representam um único registro. Cadastrar outro imóvel exige liberar esse cadastro; não existe uma coleção de imóveis.
5. **Decisão de ajuste + fonte:** Usar uma lista para armazenar os registros e adicionar cada imóvel com `append()`. Para excluir pelo índice, usar `pop()`. Fonte: CRUD 2.0 e slides (páginas 4 e 9).
6. **Feedback recebido e o que mudei:** Não tenho feedback específico desse ciclo registrado. A pergunta sobre `pop()` apareceu depois, na defesa.
7. **Próximo passo:** Localizar imóveis pelo código e evitar códigos repetidos.

## 🟠 CICLO 08 — 14/10 — Busca/consulta e introdução a dicionários e matrizes

<details>
<summary>📘 Orientações do Ciclo 08</summary>

- **Sem Campo do Protocolo hoje.** Preencha o Registro do Ciclo 08.
- Explique **por que cada item do seu catálogo virou um dicionário** (chave → valor) em vez de uma lista de valores soltos.
- Item 4: registre **qual busca falhou** (item inexistente, tipo diferente — `"2"` ≠ `2`, chave com maiúscula errada) e a causa técnica.
- Se usou o lote de dados defeituoso, registre **qual registro** quebrou a busca.
- Item 5: cite a fonte (*Pense em Python*, cap. 11, ou outra).
</details>

#### Registro do Ciclo 08 — 14/10
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Aprender a buscar um imóvel pelo código e acessar os campos de um registro.
2. **O que implementei (commits / arquivos / links):** Não tenho commit em 14/10. A busca por código e a edição dos registros aparecem no CRUD 2.0, publicado em 18/11. Os registros ficaram em listas, não em dicionários.
3. **Objeto(s) de conhecimento mobilizado(s):** Busca linear, índices, comparação de valores, estruturas de dados e dicionários como possível alternativa.
4. **Desvio ou erro encontrado + causa técnica:** O acesso a campos por índices exige saber a posição de cada informação. Não anotei uma falha de busca dessa aula e não tive acesso ao lote oficial.
5. **Decisão de ajuste + fonte:** Manter as listas na versão 2.0 e comparar o código informado com o código armazenado em cada registro. Não passei os registros para dicionários. Fonte: CRUD 2.0 e slides (páginas 4 e 9).
6. **Feedback recebido e o que mudei:** Não anotei o feedback desse ciclo.
7. **Próximo passo:** Completar as operações de cadastro, consulta, atualização e exclusão.

---

# 🔵 GRUPO 3 — prazo quinta 26/11 às 23h59

> **Janela:** sábado 21/11 → quinta 26/11. **O que entregar:** Registros dos Ciclos 09, 10, 11 e 12 · Campo 05 (duas revisões por pares) · Campo 06 · Campo 07.
>
> ⚠️ O prazo vem **um dia depois da P2 (25/11)**. Os Campos 06 e 07 dependem de todo o Logbook: deixe-os para o final, mas **adiante o rascunho do 6c e do 7a/7b antes da Defesa (18/11)**.

**Checklist do Grupo 3**
- [x] Registros dos Ciclos 09, 10, 11 e 12 com os 7 itens
- [ ] Campo 05: duas revisões (Ciclos 09 e 12), blocos 5a a 5e
- [x] Campo 06: decisão autônoma, lacuna com plano, pergunta da banca com 5 linhas ou mais
- [x] Campo 07: 7a a 7e, com 3 objetos, 2 equívocos corrigidos e transferência
- [x] Coerência entre Campo 01 e Campo 07
- [ ] Painel de acompanhamento completo

## 🔵 CICLO 09 — 21/10 — Atualização e exclusão: CRUD completo

<details>
<summary>📘 Orientações do Ciclo 09 — Registro + Campo 05 (revisão por pares nº 1)</summary>

- Neste ciclo seu CRUD ficou **completo** (Create, Read, Update, Delete). Preencha o Registro do Ciclo 09.
- **Item 4:** *atualizar* ou *excluir* item inexistente, e excluir durante um laço (a lista muda de tamanho e itens são pulados) são erros comuns.
- **Campo 05 — Registro de Revisão por Pares.** Você passa a ser **revisor** do CRUD de um colega.
  - Cada revisão tem **um registro** (copie a seção do Campo 05) com o nome e o link do repositório revisado.
  - **Revise o processo, não só o código:** o que foi decidido, em que objeto de conhecimento se apoia, com que fonte.
  - **5a:** liste as etapas da revisão (ex.: rodar o CRUD, testar com o lote de dados com defeito, ler o código, registrar achados, devolver feedback).
  - **5b:** liste os insumos que usou (lote de dados, casos de teste, `requisitos.md`) com quantidade planejada, utilizada e variação.
  - **5c:** diga se a solução do colega atende ao critério (Sim/Parcialmente/Não) e **qual critério** usou (ex.: requisito do `requisitos.md`).
  - **5d:** riscos da revisão (ex.: não conseguir rodar o código do colega) e como mitigou.
  - **5e:** registre **cada decisão técnica** da revisão com **data, responsável, objeto de conhecimento e fundamentação/referência**. *Sem objeto e sem referência, não é rastreável.*
  - Feedback ao colega: **específico e respeitoso** (o que está bom, o que quebrou, como reproduzir, sugestão).
</details>

#### Registro do Ciclo 09 — 21/10
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Completar as quatro operações do CRUD e identificar o imóvel correto.
2. **O que implementei (commits / arquivos / links):** Commit de 21/10: CRUD fase 1 projeto imobiliário (`CRUD_fase_1.py`). A versão 1.0 permite cadastrar, consultar, atualizar e excluir um imóvel. A versão 2.0 (18/11) amplia para vários imóveis.
3. **Objeto(s) de conhecimento mobilizado(s):** CRUD (Create, Read, Update, Delete), condicionais, laços, variáveis booleanas e, na versão 2.0, listas e índices.
4. **Desvio ou erro encontrado + causa técnica:** O CRUD 1.0 não mantém mais de um imóvel ao mesmo tempo. Na versão 2.0, excluir o registro correto exige localizar o seu índice e não continuar percorrendo a lista após a remoção.
5. **Decisão de ajuste + fonte:** Na fase 1, controlar a existência do cadastro com uma variável booleana. Na fase 2, verificar código duplicado e remover por índice com `enumerate()` e `pop()`, encerrando o laço com `break`. Fonte: os dois CRUDs e slides (página 9).
6. **Feedback recebido e o que mudei:** Não anotei a devolutiva dessa aula. Registrei a revisão do código do Ricardo no Campo 05.
7. **Próximo passo:** Melhorar validações e organizar o código para facilitar a manutenção.

### 🧩 CAMPO 05 — Registro de Revisão por Pares
*Adaptação do **Logbook do Time** (Apêndice C) para o CRUD individual. Documento atualizado pelo **revisor**. Cada decisão técnica relevante deve ter associado o objeto de conhecimento correspondente.*

> ⚠️ **Nota de adaptação:** o Apêndice C original prevê Gestor, Responsável Técnico, Analista de Qualidade e Comunicador. Como o CRUD é **individual** e os alunos atuam como **revisores**, mantive os blocos 5a a 5e e troquei os papéis por **Autor** (dono do CRUD) e **Revisor** (você). *Pendente de validação do professor/NDE.*

> **O Logbook de revisão é um registro de conhecimento em ação.** Cada decisão técnica relevante deve estar associada ao objeto de conhecimento que a fundamenta, à justificativa técnica e à referência utilizada. Registros sem esse vínculo não são aceitos.

#### Revisão nº 1

*Registro em 30/11/2026. A revisão foi feita pela leitura do código, com auxílio de IA. Não executei o programa nem confirmei o envio do feedback.*

| | |
|---|---|
| **Autor do CRUD revisado** | Ricardo Santiago |
| **Repositório revisado** | [Aulas](https://github.com/Ricardoqs20/Aulas/tree/main) — `Hamburgueria.py` |
| **Revisor** | Kenzo Fernandes Murata |
| **Unidade curricular / Semestre** | Algoritmos e Programação · 2026.2 |
| **Ciclo / data** | Ciclo 09 · registro em 30/11/2026 |

**5a. AVANÇO DO PROCESSO DE REVISÃO:**

| ETAPA DO PROCESSO | RESPONSÁVEL | PRAZO | STATUS | DESVIO / JUSTIFICATIVA |
|---|---|---|---|---|
| Obter código e Logbook | Revisor / Autor | 30/11 | Concluída | Materiais compartilhados pelo colega. |
| Ler o menu e submenus | Revisor | 30/11 | Concluída | Análise por leitura do código, com auxílio de IA. |
| Verificar entradas inválidas | Revisor | 30/11 | Parcial | Li o código, mas não executei os testes. |
| Registrar pontos positivos e limites | Revisor | 30/11 | Concluída | Pontos registrados abaixo. |
| Devolver feedback ao colega | Revisor | A combinar | Pendente | Envio ainda não confirmado. |

**5b. ANÁLISE DE INSUMOS E CRITÉRIOS DE QUALIDADE:**

| RECURSO | QTDE PLANEJADA | QTDE UTILIZADA | VARIAÇÃO | JUSTIFICATIVA TÉCNICA |
|---|---|---|---|---|
| Código Python | 1 | 1 | 0 | Conferir menu e personalização. |
| Logbook do colega | 1 | 1 | 0 | Entender os motivos das decisões. |
| Casos de teste propostos | 3 | 0 executados | −3 | Não houve execução; apenas análise de fluxo. |
| Lote oficial de dados defeituosos | 1 | 0 | −1 | Não tive acesso ao lote. |

As quantidades planejadas foram estimadas em 30/11.

**5c. CONTROLE DE QUALIDADE:**
- **Critério ou norma técnica:** funcionamento lógico do menu, validação de entradas, organização do código e presença das quatro operações CRUD. Não tive acesso aos requisitos oficiais específicos do colega.
- **A solução atende?** ☑ Parcialmente.
- **Pontos positivos:** menu contínuo com `while True`, decisões com `if/elif/else` e submenus com `break` para avançar. A montagem personalizada mantém as escolhas em variáveis separadas.
- **Limites:** se o usuário digitar letras ou deixar a entrada vazia, o `int(input())` pode gerar `ValueError`. A parte dos acompanhamentos tem vários blocos repetidos. O sistema também não guarda um histórico dos pedidos nem permite editar e excluir os pedidos já feitos.
- **Casos propostos para teste (não executados):** opção numérica válida (esperado: avançar); número fora do intervalo (esperado: repetir pergunta); letra ou entrada vazia (pela leitura, pode causar `ValueError`).

**5d. GESTÃO DE RISCOS:**
- **Risco:** tirar conclusões sem executar o programa ou avaliar o projeto por requisitos que não conheço.
- **Estratégia de mitigação:** deixar claro o que observei no código e quais testes ainda precisam ser feitos.

**5e. RASTREABILIDADE DAS DECISÕES TÉCNICAS — COM VÍNCULO AO CONTEÚDO:**

| DATA | DECISÃO TÉCNICA | RESP. | OBJETO DE CONHECIMENTO MOBILIZADO | FUNDAMENTAÇÃO / REFERÊNCIA |
|---|---|---|---|---|
| 30/11/26 | Manter a organização dos menus e o `break` nos submenus. | Revisor | Laços e condicionais | `Hamburgueria.py` e Campo 03 de Ricardo. |
| 30/11/26 | Sugerir validação antes da conversão ou tratamento de `ValueError`. | Revisor | Tipos de dados e exceções | `int(input())` no código e Campo 06 de Ricardo. |
| 30/11/26 | Sugerir listas para armazenar acompanhamentos e diminuir a repetição, quando permitido. | Revisor | Listas e iteração | Blocos repetidos do código; comparação com o IMOBIKENZO 2.0. |
| 30/11/26 | Sugerir histórico de pedidos se o projeto precisar oferecer CRUD completo. | Revisor | Estruturas de dados e CRUD | Código compartilhado e Campo 06 de Ricardo. |

**Feedback proposto (envio não confirmado):** Gostei da organização dos menus e da maneira como cada etapa da montagem fica separada. Sugiro melhorar a validação para letras e entradas vazias e, quando for permitido usar listas, reduzir a repetição dos blocos de acompanhamentos.

> **IMPORTANTE:** Decisão registrada sem objeto de conhecimento associado e sem referência é considerada **não rastreável** e não conta para a avaliação formativa. O vínculo entre processo e conteúdo é obrigatório em todas as decisões relevantes.

## 🔵 CICLO 10 — 28/10 — Modularização: funções

<details>
<summary>📘 Orientações do Ciclo 10</summary>

- **Sem Campo do Protocolo hoje.** Preencha o Registro do Ciclo 10.
- Explique **como dividiu** o CRUD em funções (`cadastrar()`, `buscar()`, `alterar()`, `excluir()`, `listar()`, `menu()`) e **por que** cada função tem aquela responsabilidade.
- Item 4: erros típicos — variável fora de escopo, função sem `return`, parâmetro na ordem errada.
- Compare o código **antes e depois** da refatoração: o que ficou mais claro? Registre no item 6 o feedback do colega que fez a *peer review*.
</details>

#### Registro do Ciclo 10 — 28/10
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Entender como funções podem ajudar a organizar um programa extenso.
2. **O que implementei (commits / arquivos / links):** Não tenho commit em 28/10 e ainda não dividi o CRUD em funções próprias. Os CRUDs 1.0 e 2.0 mantêm as operações no fluxo principal.
3. **Objeto(s) de conhecimento mobilizado(s):** Funções, `def`, parâmetros, retorno, escopo e modularização (conteúdos a aprofundar).
4. **Desvio ou erro encontrado + causa técnica:** Ainda tenho dificuldade em definir e organizar funções. Como ainda não dividi o programa em funções, o código ficou extenso e mais difícil de organizar.
5. **Decisão de ajuste + fonte:** Ainda não usei `def` no CRUD. Quero praticar a separação das operações de cadastro, consulta, edição e exclusão em exercícios menores. Fonte: minha dúvida sobre funções e explicação do ChatGPT em 30/11.
6. **Feedback recebido e o que mudei:** Não anotei feedback sobre a divisão em funções.
7. **Próximo passo:** Praticar funções com parâmetros e retornos conforme o plano do Campo 06.

## 🔵 CICLO 11 — 04/11 — Recursividade

<details>
<summary>📘 Orientações do Ciclo 11 — Registro + Campo 06 (Grupo 3)</summary>

- Preencha o Registro do Ciclo 11 (caso base, chamada recursiva, pilha de execução).
- **Campo 06 — Próximos passos para a defesa** · *individual · quinta 26/11, 23h59*. Prepare-se para a **Defesa Técnica de quarta 18/11**: como o prazo é posterior à defesa, **adiante pelo menos o 6c** (pergunta da banca e resposta) e leve-o para a arguição.
  - **6a.** Uma **decisão técnica que você defende com plena autonomia**: algo que aprendeu e **é exclusivamente seu**, que nenhum colega consegue explicar por você.
  - **6b.** Uma **lacuna técnica real** e um **plano de ação** com passos e datas para saná-la antes da defesa.
  - **6c.** Uma **pergunta que a banca pode fazer** (nível de Avaliação ou Criação) e a sua **resposta fundamentada em, no mínimo, 5 linhas**, com o objeto de conhecimento e a fonte.
  - Dica: leia a **Rubrica de Defesa Técnica** (no Encerramento) e escolha uma pergunta que teste *aplicação*, *evolução* ou *transferência*.
</details>

#### Registro do Ciclo 11 — 04/11
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Compreender recursividade e avaliar se ela é necessária para o meu CRUD.
2. **O que implementei (commits / arquivos / links):** Não tenho commit em 04/11. Não implementei recursividade em nenhuma das duas versões do IMOBIKENZO.
3. **Objeto(s) de conhecimento mobilizado(s):** Recursividade, caso base, chamada recursiva e pilha de execução (conteúdos ainda não dominados).
4. **Desvio ou erro encontrado + causa técnica:** Como não usei recursividade no projeto, não tenho um erro desse tipo para registrar. Ainda preciso estudar melhor o conteúdo.
5. **Decisão de ajuste + fonte:** Mantive `while` e `for` nas operações do CRUD, pois consegui realizar essas operações sem recursividade. Fonte: estrutura dos dois códigos e tema do ciclo no modelo AFP.
6. **Feedback recebido e o que mudei:** Não anotei feedback sobre recursividade.
7. **Próximo passo:** Estudar caso base e chamadas recursivas em exercícios separados do projeto.

### 🧩 CAMPO 06 — Próximos passos para a defesa

*AV Qualis — Grupo 3 | Individual | Quinta 26/11, 23h59*

*Preenchimento tardio em 30/11/2026, após a defesa.*

**6a. Decisão técnica que defendo com plena autonomia:**

> Uma decisão do projeto é usar códigos únicos para identificar os imóveis. Antes de cadastrar, um `for` percorre a lista para verificar se o código já existe. Se existir, o cadastro com esse código não é permitido. Isso evita duplicidades e ajuda a localizar o imóvel correto nas operações de consulta, atualização e exclusão. Conceitos: listas, variáveis booleanas, condicionais e laços. Fonte: CRUD 2.0 e slides (página 9).

**6b. Lacuna técnica e plano de ação para saná-la:**
- **Lacuna:** ainda tenho dificuldade com funções próprias (`def`), parâmetros, retornos e organização das funções.
- **Plano de ação (proposto após a defesa):**
  - 01/12/2026: revisar funções no Curso em Vídeo de Python, de Gustavo Guanabara.
  - 02/12/2026: praticar funções simples com parâmetros e retornos.
  - 03/12/2026: estudar como separar as operações de um CRUD em funções.
  - 04/12/2026: fazer exercícios e revisar os conceitos.

**6c. Pergunta da banca — com resposta fundamentada (revisada após a defesa):**
- **Pergunta:** Por que utilizar `pop()` em vez de `remove()` na exclusão de um imóvel?
- **Resposta:**

> O `pop()` remove um elemento de uma lista pelo índice.
>
> O `remove()` remove a primeira ocorrência de um valor igual ao informado.
>
> No IMOBIKENZO 2.0, o `enumerate()` fornece o índice e o registro enquanto percorro a lista.
>
> Ao encontrar o imóvel pelo código, posso usar `pop()` com o índice que já identifiquei.
>
> Depois da exclusão, o `break` encerra o laço e evita continuar percorrendo a lista modificada.
>
> Também seria possível usar `remove()` com o registro completo, mas `pop()` faz sentido nessa estrutura porque já tenho o índice.

**Objeto de conhecimento mobilizado:** listas, índices, métodos de listas, funções embutidas e repetição.

**Fonte:** CRUD 2.0, slides (página 9) e interação com o ChatGPT em 30/11/2026. Estudei essa explicação depois da apresentação. Minha resposta na hora está no registro da defesa.

## 🔵 CICLO 12 — 11/11 — Refatoração e qualidade de código

<details>
<summary>📘 Orientações do Ciclo 12 — Registro + Campo 05 (revisão nº 2) + início do Campo 07</summary>

- Preencha o Registro do Ciclo 12. Registre o que revisou: código duplicado, nomes ruins, funções grandes, comentários desnecessários, lógica confusa.
- **Campo 05 — Revisão por pares nº 2.** Foque em **qualidade**: o CRUD do colega resiste aos casos de teste (mínimos, máximos, inválidos, entradas vazias) e ao **lote de dados com defeito**? Use a seção abaixo (copie o bloco *Revisão nº 1* do Ciclo 09 e preencha novamente).
- **Campo 07 — Evolução conceitual** · *individual · quinta 26/11, 23h59.* Comece agora, enquanto a memória do semestre está fresca; leve o rascunho de 7a e 7b para a Defesa de 18/11. Dicas por item:
  - **7a.** Releia o **Campo 01** e resuma o que você *pensava* e *achava que sabia*. Seja honesto, mesmo se o Campo 01 estiver "errado".
  - **7b.** Pelo menos **3 objetos de conhecimento** na tabela: o que você *não dominava*, o que *aprendeu e consegue demonstrar* e a **evidência** (em qual Campo ou ciclo do Logbook aparece).
  - **7c.** Pelo menos **2 equívocos corrigidos**, dizendo **o que os corrigiu** (Fechamento Teórico, pesquisa, *Peer Review*, arguição, devolutiva da P1).
  - **7d.** **Transferência:** um exemplo concreto de aplicar o que aprendeu em um **contexto diferente** do CRUD (outra área do seu curso ou outro tipo de sistema).
  - **7e.** Avaliação honesta do que **ainda não domina** e vai aprofundar.
</details>

#### Registro do Ciclo 12 — 11/11
*Preenchido com atraso em 30/11/2026.*

1. **Desafio do ciclo (em 1 frase):** Melhorar a qualidade do CRUD, principalmente a validação, a duplicidade e a exclusão.
2. **O que implementei (commits / arquivos / links):** Não tenho commit em 11/11. A evolução foi publicada em 18/11: Criar crud_fase_2.py. A versão 2.0 usa listas, busca por código, edição de campos e resumo de disponibilidade.
3. **Objeto(s) de conhecimento mobilizado(s):** Validação de entradas, tratamento de exceções, iteração, índices e qualidade de código.
4. **Desvio ou erro encontrado + causa técnica:** A versão 1.0 permite apenas um cadastro e tem conversões que podem falhar. A versão 2.0 melhora as validações, mas os dados ainda ficam na memória e o programa não foi dividido em funções próprias.
5. **Decisão de ajuste + fonte:** Usar `try/except ValueError` para conversão do preço, verificar código repetido e confirmar a exclusão. Fonte: CRUD 2.0 e slides (páginas 6 e 9). Não realizei uma refatoração completa com funções.
6. **Feedback recebido e o que mudei:** Na defesa de 18/11, o professor perguntou por que usei `pop()` em vez de `remove()`. Estudei essa diferença depois e registrei nos Campos 04 e 06. Não fiz um novo commit do código depois da defesa.
7. **Próximo passo:** Estudar funções, persistência de dados e testes. A segunda revisão por pares não foi realizada.

### 🧩 CAMPO 05 — Registro de Revisão por Pares (revisão nº 2)

*Registro de pendência em 30/11/2026.*

Não fiz a segunda revisão por pares. Revisei apenas o projeto do Ricardo Santiago, registrado no Ciclo 09.

| | |
|---|---|
| **Autor do CRUD revisado** | Não definido |
| **Repositório revisado** | Não definido |
| **Revisor** | Kenzo Fernandes Murata |
| **Ciclo / data** | Ciclo 12 · pendente |

**5a. Avanço do processo:** Não iniciado.

**5b. Insumos:** Não utilizados.

**5c. Controle de qualidade:** Não avaliado.

**5d. Gestão de riscos:** Não se aplica sem revisão realizada.

**5e. Decisões técnicas:** Nenhuma registrada.

### 🧩 CAMPO 07 — Evolução conceitual

*AV Qualis — Grupo 3 | Individual | Quinta 26/11, 23h59*

*Preenchimento tardio em 30/11/2026.*

**7a. O que eu pensava no início do ciclo:**

> Eu tinha uma base de variáveis, condicionais e laços de repetição, mas tinha dificuldade para organizar um código grande. No diagnóstico tardio do Campo 01, considerei que o CRUD funcionava, mas que ainda faltava implementar coisas como um banco de dados para usar o sistema de verdade. Também tinha dúvidas sobre operações de listas e funções.

**7b. O que aprendi:**

| OBJETO DE CONHECIMENTO | O QUE EU NÃO DOMINAVA | O QUE APRENDI E CONSIGO DEMONSTRAR | EVIDÊNCIA |
|---|---|---|---|
| Variáveis e tipos de dados | Organizar e validar os dados do cadastro. | Separar texto, números e valores booleanos conforme o campo. | Campos 01 e 03; CRUD 1.0 |
| Condicionais | Estruturar as condições dentro de um programa maior. | Controlar as opções do menu e validar os dados. | Ciclos 04 e 05; CRUD 1.0 |
| Laços de repetição | Organizar as repetições nas operações. | Manter o menu ativo e percorrer registros para verificar códigos duplicados. | Campos 03 e 06; slides |
| Listas | Manipular vários registros e suas posições. | Adicionar, localizar, atualizar e excluir imóveis da lista. | Campos 03 e 04; CRUD 2.0 |
| Tratamento de exceções | Lidar com uma conversão inválida sem parar o programa. | Entender o uso de `try/except ValueError` na conversão do preço. | Campo 03; slides, página 9 |

**7c. Conceitos que precisei corrigir ao longo do ciclo:**
1. **Limitação inicial:** usar somente variáveis individuais para guardar os imóveis. **Correção:** listas permitem manter vários registros em memória. **O que corrigiu:** estudo de listas e passagem do CRUD 1.0 para o 2.0. A primeira versão foi feita sem listas por exigência da atividade, não porque essa estrutura fosse necessariamente a melhor para todos os casos.
2. **Limitação inicial:** depender de conversões diretas para receber dados numéricos. **Correção:** uma entrada incompatível pode gerar erro, então é preciso validar a entrada ou tratar exceções. **O que corrigiu:** análise dos desafios e comparação das validações das duas versões.

**7d. Transferência — aplicação em outro contexto:**

> Em um controle de estoque, eu poderia utilizar listas para guardar produtos, condicionais para validar preços e quantidades e laços para encontrar um produto pelo código. Também poderia verificar códigos duplicados e tratar entradas inválidas, da mesma forma que no IMOBIKENZO.

**7e. Avaliação honesta do próprio percurso:**

> Evoluí na organização dos códigos, nas listas e nas validações. Ainda preciso estudar melhor funções, recursividade e persistência de dados. Quero aprender esses conceitos para conseguir desenvolver sistemas mais organizados e que não percam as informações quando forem fechados.

---

# 🏁 DEFESA TÉCNICA — quarta 18/11

<details>
<summary>📘 Orientações para a Defesa Técnica e preparação</summary>

**A Defesa é antes dos prazos dos Grupos 2 e 3.** Você será arguido sobre o que já estiver registrado e commitado. Priorize, até **terça 17/11**:
- [ ] **Grupo 1 entregue** (prazo 16/11): Identificação, Registros 01 a 04, Campos 01 e 02.
- [ ] **Campo 04 (IA)** e **Campo 03** ao menos em rascunho, para sustentar as perguntas sobre decisões (critérios 2 e 5).
- [ ] **Campo 06c** (pergunta da banca e resposta) e **rascunho de 7a e 7b**, para sustentar a evolução conceitual (critério 3).
- [ ] Registros dos Ciclos já feitos, mesmo que ainda não "entregues" no prazo do grupo.
- [ ] `README.md`, `docs/` e CRUD rodando.
- [ ] Você consegue explicar **cada linha** do seu código e **cada decisão** registrada.
- Os demais itens seguem com os prazos dos grupos (21/11 e 26/11). A banca pode consultar o histórico do Git.

**A Defesa Técnica é individual.** Você será arguido sobre o que registrou. Cada aluno recebe pelo menos **1 questão** nos níveis de **Avaliação** ou **Criação** (taxonomia de Bloom).

**Como a Rubrica se liga ao seu Logbook:**

| Critério da Rubrica | Onde você prepara a evidência |
|---|---|
| 1. Domínio dos objetos de conhecimento | Campos 01, 02 e 07b |
| 2. Aplicação do conteúdo à solução ⚠️ *inegociável* | Registros dos ciclos (itens 3 e 5), Campo 03c e Campo 05e |
| 3. Evolução conceitual ⚠️ *inegociável* | Campo 01 → Campo 07 (7a, 7b e 7c; leve o rascunho) |
| 4. Capacidade de transferência | Campo 07d |
| 5. Argumentação sob pressão | Campo 06c e Campo 04e |
| 6. Autonomia intelectual e coerência com o Logbook | Todo o Logbook (principalmente Campos 04 e 06a) |

**Treino:** peça a um colega que faça 3 perguntas "imprevistas" sobre o seu CRUD e responda **sem consultar** o Logbook. Se não conseguir, volte ao Campo 06b.
</details>

## 🧩 RUBRICA DE DEFESA TÉCNICA (revisada)
*Avaliação individual de cada membro na Semana 16. Cada membro recebe ao menos 1 questão nos níveis de Avaliação ou Criação da Taxonomia de Bloom. Critérios revisados para medir aprendizagem, aplicação, evolução e transferência do conteúdo.*

| | |
|---|---|
| **Nome** | Kenzo Fernandes Murata |
| **Curso / Time / Função** | Engenharia de Software · 2º período · Autor do IMOBIKENZO |

<details>
<summary>🔒 Uso do professor — rubrica completa</summary>

| CRITÉRIO | EXCELENTE (4,0) | SATISFATÓRIO (3,0) | INSATISFATÓRIO (2,0) | AUSENTE (0) |
|---|---|---|---|---|
| **1. DOMÍNIO DOS OBJETOS DE CONHECIMENTO** — Responde com precisão técnica, sem apoio dos colegas, demonstrando aprendizagem do conteúdo. | Responde com precisão e profundidade, nomeando os objetos de conhecimento mobilizados sem hesitação. | Responde com precisão, com imprecisões pontuais que não comprometem o raciocínio. | Responde de forma vaga, com erros conceituais relevantes ou dependendo dos colegas. | Não responde ou demonstra desconhecimento total. |
| **2. APLICAÇÃO DO CONTEÚDO À SOLUÇÃO** — Demonstra como os objetos de conhecimento fundamentaram as decisões do processo. | Explicita com precisão qual objeto de conhecimento fundamentou cada decisão relevante do processo investigativo, citando referência e demonstrando por que aquele conhecimento era o mais adequado. | Estabelece a relação conteúdo-decisão na maioria das perguntas, com alguma imprecisão pontual. | Não consegue explicitar a relação entre o conteúdo e as decisões do processo investigativo com clareza. | Não demonstra nenhuma relação entre os objetos de conhecimento e as decisões tomadas. |
| **3. EVOLUÇÃO CONCEITUAL** — Demonstra aprendizagem em relação ao que sabia no início do ciclo. | Identifica com precisão o que aprendeu, o que corrigiu e como o conhecimento evoluiu ao longo do ciclo. | Demonstra evolução em parte dos conceitos trabalhados, com alguma dificuldade de articular a trajetória. | Dificuldade em identificar diferenças entre o que sabia no início e o que domina agora. | Não demonstra nenhuma percepção de evolução conceitual ao longo do ciclo. |
| **4. CAPACIDADE DE TRANSFERÊNCIA** — Aplica o conhecimento a um contexto diferente do problema trabalhado. | Consegue transferir o aprendizado para um contexto novo com fundamentação técnica precisa. | Realiza a transferência com imprecisões que não comprometem a lógica do raciocínio. | Demonstra dificuldade em aplicar o conhecimento a contextos diferentes do problema original. | Não consegue realizar nenhuma transferência do conhecimento para contexto diferente. |
| **5. ARGUMENTAÇÃO SOB PRESSÃO** — Mantém coerência técnica diante de questionamentos imprevistos. | Mantém raciocínio coerente, reconhece limites com honestidade e reformula com fundamentação. | Mantém coerência na maior parte, com hesitações pontuais sem perda do fio técnico. | Fragilidade técnica diante de questionamentos imprevistos. | Não sustenta argumentação técnica diante de nenhum questionamento. |
| **6. AUTONOMIA INTELECTUAL E COERÊNCIA COM O LOGBOOK** — Defende o que registrou com consciência e sem depender do grupo. | Defende com precisão as decisões do Logbook, demonstrando autoria plena e independência intelectual. | Defende a maioria das decisões com coerência, com alguma imprecisão ou apoio pontual. | Depende dos colegas ou demonstra desconhecimento de parte do que registrou no próprio Logbook. | Não reconhece o que registrou ou não demonstra autonomia intelectual durante a arguição. |

**PONTUAÇÃO:** _____ / 24,0 **CONCEITO:** _____________

**Conversão:** 20–24 = Excelente (4,0) | 14–19 = Satisfatório (3,0) | 8–13 = Insatisfatório (2,0) | < 8 = Ausente (0)

> ⚠️ **Critérios 2 (Aplicação) e 3 (Evolução Conceitual) são inegociáveis — AUSENTE em qualquer um deles implica nota máxima de 2,0 na Defesa, independentemente do desempenho nos demais.**

**OBSERVAÇÕES:** _…_

**Professor(a):** _________________  **Data:** ___________
</details>

### Registro do Encerramento — 18/11

*Registro feito em 30/11/2026 sobre a apresentação de 18/11/2026.*

1. **O que apresentei/defendi:** apresentei o IMOBIKENZO 2.0 com slides, mostrando a evolução do cadastro único para vários imóveis, as funcionalidades e os principais desafios.
2. **Objeto(s) de conhecimento que a banca explorou:** listas e métodos de exclusão de elementos.
3. **Pergunta que mais me desafiou e como respondi:** o professor perguntou por que usei `pop()` em vez de `remove()`. Minha resposta na hora foi “Porque eu quis.” O professor respondeu “Tá bom.” Depois da defesa, estudei melhor a diferença e registrei a explicação técnica no Campo 06c.
4. **O que levo deste semestre para o próximo módulo:** além de conseguir desenvolver o código, preciso saber explicar por que uma solução foi escolhida e quais são os limites dela.

---

# 🆘 Estou atrasado no Logbook. E agora?

1. **Não apague nem "retroescreva" o passado.** Preencha agora e **escreva a data real** do preenchimento (ex.: *"preenchido com atraso em 12/11"*).
2. **Campo 01 e Checkpoint (sem consulta):** se perdeu a janela, registre **o que sabe hoje, sem consultar nada**, marcando-o como *preenchimento tardio*. Combine o tratamento com o professor.
3. **Priorize a ordem dos grupos:** Grupo 1 (16/11) → Defesa (18/11) → Grupo 2 (21/11) → Grupo 3 (26/11). Dentro de cada grupo, os Campos vêm antes dos Registros.
4. **Use o histórico do Git** (`git log --oneline`) para reconstruir o que fez em cada ciclo — ele é uma evidência melhor que a memória.
5. **Fale com o professor** antes do prazo, não depois.
