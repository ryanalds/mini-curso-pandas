# 🐼 Mini-curso de Pandas 📊

```
 ____                 _
|  _ \ __ _ _ __   __| | __ _ ___
| |_) / _` | '_ \ / _` |/ _` / __|
|  __/ (_| | | | | (_| | (_| \__ \
|_|   \__,_|_| |_|\__,_|\__,_|___/

        🐍 Python  +  🐼 pandas  +  📊 Matplotlib
```

**Aprenda a manipular e visualizar dados com Python**

`🐍 Python 3.10+` · `🐼 pandas` · `📊 Matplotlib`

---

## 🗺️ Roadmap da configuração

```
  🐍 Python        📥 Clonar        📦 Criar         ⚡ Ativar
  instalado   ──▶  repositório ──▶  .venv      ──▶  .venv
     [1]              [2]             [3]             [4]
                                                       │
                                                       ▼
  🎉 Pronto!  ◀──  ✅ Testar   ◀──  🐼📊 Instalar ◀──  🔧 Atualizar
  para a aula      instalação       pandas +        pip
                      [7]           matplotlib       [5]
                                       [6]
```

| Etapa | O que fazemos | Status |
| :---: | --- | :---: |
| 1️⃣ | 🐍 Verificar o Python | ⬜ |
| 2️⃣ | 📥 Clonar o repositório | ⬜ |
| 3️⃣ | 📦 Criar o ambiente virtual `.venv` | ⬜ |
| 4️⃣ | ⚡ Ativar o ambiente virtual | ⬜ |
| 5️⃣ | 🔧 Atualizar o `pip` | ⬜ |
| 6️⃣ | 🐼 Instalar pandas e Matplotlib | ⬜ |
| 7️⃣ | ✅ Verificar a instalação | ⬜ |

---

## 🧰 Pré-requisitos

- 🐍 **Python 3.10 ou mais recente**
- 🌿 **Git** (para clonar o repositório)
- 💻 Um terminal (Terminal no Linux/macOS, PowerShell no Windows)
- 📝 Um editor de código (recomendado: [VS Code](https://code.visualstudio.com/))

> 🖥️ Os comandos aparecem separados por sistema:
> 🐧 **Linux** · 🍎 **macOS** · 🪟 **Windows**

---

## ☁️ Usando o GitHub Codespaces (sem instalar nada)

Não quer (ou não pode) instalar o Python no seu computador? Dá para fazer o curso inteiro **no navegador** com o GitHub Codespaces: ele cria uma máquina na nuvem com o VS Code, o Python e o Git já instalados.

```
  🌐 Navegador ──▶ 📂 Repositório no GitHub ──▶ ☁️ Codespace (VS Code na nuvem)
                                                   🐍 Python  🌿 Git  ✅ prontos
```

**Como abrir:**

1. 🔑 Entre na sua conta do [GitHub](https://github.com/) (crie uma, se não tiver: é gratuito).
2. 📂 Abra a página deste repositório.
3. 🟩 Clique em **Code** → aba **Codespaces** → **Create codespace on main**.
4. ⏳ Espere carregar: vai abrir um VS Code no navegador, já dentro da pasta do projeto.
5. 💻 Abra o terminal com `` Ctrl+` `` (ou menu ☰ → **Terminal** → **New Terminal**).

**Quais etapas fazer:**

| Etapa | No Codespaces |
| :---: | --- |
| 1️⃣ Verificar o Python | ⏭️ Pode pular: o Python já vem instalado |
| 2️⃣ Clonar o repositório | ⏭️ Pode pular: o Codespace já abre com o projeto |
| 3️⃣ a 7️⃣ | ✅ Faça normalmente, usando os comandos de **🐧 Linux** |

> 🖼️ **Os gráficos não abrem em uma janela.** O Codespace é uma máquina na nuvem **sem tela**, então o `plt.show()` não mostra nada (pode aparecer um aviso como `FigureCanvasAgg is non-interactive`; não é erro). Para ver o gráfico, abra a pasta `saida/` no explorador de arquivos à esquerda e **clique no `.png`** salvo pelo `savefig()`.
>
> 💸 A conta gratuita do GitHub tem uma cota mensal de horas de Codespaces, mais do que suficiente para a aula. Quando terminar, pare o Codespace em [github.com/codespaces](https://github.com/codespaces) para não gastar horas à toa.

---

## 1️⃣ 🐍 Verificar se o Python está instalado

🐧🍎 **Linux / macOS**

```bash
python3 --version
```

🪟 **Windows (PowerShell)**

```powershell
python --version
```

✔️ A saída deve ser algo como `Python 3.12.x`.

❌ **Comando não encontrado?** Instale o Python:

- 🪟 **Windows:** baixe em [python.org/downloads](https://www.python.org/downloads/) e, na instalação, **marque a opção "Add Python to PATH"**.
- 🍎 **macOS:** `brew install python` (com [Homebrew](https://brew.sh/)) ou o instalador do python.org.
- 🐧 **Linux (Debian/Ubuntu):** `sudo apt install python3 python3-venv python3-pip`
- 🐧 **Linux (Fedora):** `sudo dnf install python3 python3-pip`

---

## 2️⃣ 📥 Clonar o repositório

```bash
git clone <URL-DO-REPOSITORIO>
cd mini-curso-pandas
```

> 💡 Substitua `<URL-DO-REPOSITORIO>` pelo link do repositório.

---

## 3️⃣ 📦 Criar o ambiente virtual (`.venv`)

> 🤔 **Por que usar um ambiente virtual?**
> Ele funciona como uma "caixinha" 📦 só para este projeto: as bibliotecas instaladas aqui não se misturam com as do resto do computador.

```
  💻 Seu computador
  ┌─────────────────────────────────────────┐
  │  🐍 Python do sistema                   │
  │                                         │
  │   ┌─────────────────────────────────┐   │
  │   │ 📦 .venv (mini-curso-pandas)    │   │
  │   │   🐼 pandas                     │   │
  │   │   📊 matplotlib                 │   │
  │   │   🔢 numpy                      │   │
  │   └─────────────────────────────────┘   │
  └─────────────────────────────────────────┘
```

🐧🍎 **Linux / macOS**

```bash
python3 -m venv .venv
```

🪟 **Windows (PowerShell)**

```powershell
python -m venv .venv
```

✔️ Uma pasta chamada `.venv` será criada dentro do projeto.

---

## 4️⃣ ⚡ Ativar o ambiente virtual

🐧🍎 **Linux / macOS**

```bash
source .venv/bin/activate
```

🪟 **Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

🪟 **Windows (Prompt de Comando / cmd)**

```cmd
.venv\Scripts\activate.bat
```

✔️ Com o ambiente ativo, `(.venv)` aparece no início da linha do terminal:

```
(.venv) usuario@maquina:~/mini-curso-pandas$
```

> ⚠️ **Erro no PowerShell** dizendo que a execução de scripts está desabilitada?
> Rode o comando abaixo **uma vez** e tente ativar novamente:
>
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

---

## 5️⃣ 🔧 Atualizar o `pip`

Com o ambiente ativado (em qualquer sistema):

```bash
python -m pip install --upgrade pip
```

> 💡 Dentro do `.venv`, o comando `python` já aponta para o Python do ambiente, inclusive no Linux/macOS.

---

## 6️⃣ 🐼📊 Instalar o pandas e o Matplotlib

```bash
pip install pandas matplotlib
```

| Biblioteca | Para que serve |
| --- | --- |
| 🐼 **pandas** | Ler, limpar, filtrar e analisar tabelas de dados |
| 📊 **Matplotlib** | Criar gráficos e visualizações |
| 🔢 **NumPy** | Cálculos numéricos (instalado automaticamente junto com o pandas) |

---

## 7️⃣ ✅ Verificar a instalação

```bash
python -c "import pandas as pd, matplotlib; print('pandas', pd.__version__); print('matplotlib', matplotlib.__version__)"
```

✔️ Saída esperada (as versões podem variar):

```
pandas 2.x.x
matplotlib 3.x.x
```

```
   🎉🎉🎉  TUDO PRONTO!  🎉🎉🎉

      ／l、
    （ﾟ､ ｡ ７    Ambiente configurado.
      l  ~ヽ      Bora pra aula de pandas! 🐼
      じしf_,)ノ
```

---

## 📚 Roteiro da aula

```
  🧱 Conceitos       📥 Extração        🔄 Transformação      📊 Visualização
  DataFrame e   ──▶  ler e explorar ──▶ limpar, criar    ──▶  filtrar e
  Series             o CSV              e salvar arquivos     gerar gráficos
     [1]                [2]                 [3]                   [4]
```

| Parte | O que vamos aprender | Status |
| :---: | --- | :---: |
| 1️⃣ | 🧱 Conceitos iniciais: `DataFrame`, `Series` e primeiros métodos | ⬜ |
| 2️⃣ | 📥 Extração: ler o CSV e conhecer os dados | ⬜ |
| 3️⃣ | 🔄 Transformação: limpar, criar colunas e gerar arquivos intermediários | ⬜ |
| 4️⃣ | 📊 Visualização: gráficos de pizza e de linha com Matplotlib | ⬜ |

> 🎬 **Nosso dataset:** [`utils/personagens_desenhos.csv`](utils/personagens_desenhos.csv), com **151 personagens** de desenhos animados e **15 colunas** (nome, espécie, idade, altura, peso, desenho, ano de estreia, país...).
>
> 📍 Rode os exemplos **na ordem** e a partir da **raiz do projeto** (`python src/app.py`), para que o caminho `utils/...` funcione.

---

### 🧱 Parte 1: Conceitos iniciais

| Conceito | O que é |
| --- | --- |
| **`DataFrame`** | Uma tabela, com linhas e colunas |
| **`Series`** | Uma única coluna (ou linha) de dados |
| **Índice** | O rótulo de cada linha (por padrão: 0, 1, 2...) |

```
                 colunas
           ┌────────┬───────┐
           │  nome  │ idade │
       ┌───┼────────┼───────┤
       │ 0 │  Ana   │  23   │
índice │ 1 │  Bia   │  26   │  ◀── o conjunto todo é um DataFrame
       │ 2 │  Caio  │  24   │
       └───┴────────┴───────┘
                        ▲
                        └── cada coluna é uma Series
```

```python
import pandas as pd

# DataFrame: a tabela inteira
df = pd.DataFrame({
    "nome": ["Ana", "Bia", "Caio"],
    "idade": [23, 26, 24],
})

# Series: uma coluna, criada do zero ou retirada do DataFrame
idades = pd.Series([21, 32, 45, 59, 12], name="idades")
print(df["idade"])            # uma coluna    -> Series
print(df[["nome", "idade"]])  # várias colunas -> DataFrame
```

**Primeiros métodos:**

| Método | Para que serve |
| --- | --- |
| `max()` / `min()` | Maior e menor valor |
| `mean()` / `median()` | Média e mediana |
| `sum()` / `count()` | Soma e quantidade de valores preenchidos |
| `describe()` | Resumo estatístico de uma vez só |

```python
print(idades.max())
print(idades.mean())
print(idades.describe())
```

✏️ **Desafio:** crie um DataFrame com 5 colegas (nome, idade e altura) e descubra a maior altura e a média de idade.

---

### 📥 Parte 2: Extração dos dados

**2.1 Ler o CSV**

```python
import pandas as pd

df = pd.read_csv("utils/personagens_desenhos.csv")
```

**2.2 Dar a primeira olhada**

| Comando | O que mostra |
| --- | --- |
| `df.head()` / `df.tail()` | As primeiras / últimas linhas |
| `df.sample(5)` | 5 linhas aleatórias |
| `df.shape` | Quantidade de (linhas, colunas) |
| `df.columns` | Os nomes das colunas |
| `df.dtypes` | O tipo de cada coluna |
| `df.info()` | Tipos, valores preenchidos e memória |

```python
print(df.head())
print(df.shape)   # (151, 15)
print(df.dtypes)
df.info()
```

> 💡 **Sem `()`:** `shape`, `columns` e `dtypes` são **atributos** (características da tabela). **Com `()`:** `head()` e `info()` são **métodos** (ações).
>
> 🔤 Textos aparecem como `str` no pandas 3 e como `object` no pandas 2.

**2.3 Investigar o conteúdo**

```python
print(df.describe())                  # resumo das colunas numéricas
print(df["especie"].unique())         # valores diferentes
print(df["desenho"].nunique())        # quantos desenhos existem?
print(df["papel"].value_counts())     # quantos personagens por papel?
print(df.isna().sum())                # valores ausentes por coluna
print(df.duplicated().sum())          # linhas repetidas
print(df.nlargest(5, "peso_kg")[["nome", "desenho", "peso_kg"]])
```

**2.4 Selecionar linhas e colunas**

```python
print(df[df["idade"] < 12])           # por uma condição
print(df.sort_values("ano_estreia"))  # ordenado
print(df.loc[df["altura_cm"].idxmax()])  # por uma função: o mais alto
```

🔎 **Para discutir em aula:**

- Por que `idade` é `float64` se as idades são números inteiros? *(dica: `NaN`)*
- **74 dos 151** personagens não têm idade. Dá para confiar na média?
- O peso médio é cerca de **77 kg**, mas a mediana é **40 kg**. Quem está puxando a média para cima?

---

### 🔄 Parte 3: Transformação

```
                                     ┌──▶ 🥧 02_personagens_por_desenho.csv
  📄 CSV original ──▶ 🧹 limpar ─────┤
                         │           └──▶ 📈 03_estreias_por_decada.csv
                         ▼
                   01_limpo.csv
```

> 🤔 **Por que gerar arquivos intermediários?** Para conferir cada etapa, recomeçar do meio sem refazer tudo e **nunca alterar o arquivo original**.

**3.1 Preparar a pasta de saída**

```python
from pathlib import Path

saida = Path("saida")
saida.mkdir(exist_ok=True)
```

**3.2 Limpar → `01_limpo.csv`**

```python
limpo = df.copy()                                        # preserva o original
limpo = limpo.dropna()                                   # remove quem tem algum valor nulo
limpo = limpo.rename(columns={"altura_cm": "altura_m"})  # renomeia a coluna
limpo["altura_m"] = limpo["altura_m"] / 100              # centímetros -> metros

limpo.to_csv(saida / "01_limpo.csv", index=False)
print(limpo.shape)   # (72, 15)
print(limpo[["nome", "altura_m"]].head(3))
```

```
            nome  altura_m
0  Homer Simpson      1.83
1  Marge Simpson      1.72
2   Bart Simpson      1.22
```

> ⚠️ O `dropna()` sem `subset` tira a linha inteira se **qualquer** coluna estiver vazia: de **151** sobram **72** personagens (a maioria cai por falta de `idade`). Decidir **o que fazer com os ausentes** faz parte da análise: aqui escolhemos ter dados completos, mesmo perdendo mais da metade.
>
> 🔁 O `dropna()` **não altera** o DataFrame: ele devolve um novo. Por isso o `limpo = limpo.dropna()`.

**3.3 🥧 Personagens por desenho → `02_personagens_por_desenho.csv`** *(para o gráfico de pizza)*

```python
contagem = limpo["desenho"].value_counts()            # quantos personagens cada desenho tem
percentual = (contagem / contagem.sum() * 100).round(1)  # quanto isso representa do total

por_desenho = pd.DataFrame({
    "personagens": contagem,
    "percentual": percentual,
})

por_desenho.to_csv(saida / "02_personagens_por_desenho.csv")
print(por_desenho.head(3))
```

```
                         personagens  percentual
desenho
Os Simpsons                        8        11.1
Naruto                             6         8.3
Avatar: A Lenda de Aang            6         8.3
```

> 💡 O nome do desenho fica no **índice** da tabela. Por isso o `to_csv` está sem `index=False`: assim o nome do desenho também vai para o CSV.

**3.4 📈 Estreias por década → `03_estreias_por_decada.csv`** *(para o gráfico de linha)*

```python
desenhos = limpo.drop_duplicates(subset="desenho")   # cada desenho conta uma vez
decada = desenhos["ano_estreia"] // 10 * 10          # 1997 -> 1990
estreias = decada.value_counts().sort_index()         # ordena por década, não por contagem

estreias.to_csv(
    saida / "03_estreias_por_decada.csv",
    index_label="decada",       # nome da coluna do índice
    header=["desenhos"],        # nome da coluna de valores
)
print(estreias)
```

```
ano_estreia
1950    1
1960    3
1980    3
1990    3
2000    5
2010    5
Name: count, dtype: int64
```

> 🤔 Um desenho tem vários personagens, por isso o `drop_duplicates`: sem ele, Os Simpsons contaria 8 vezes.
>
> 🔢 O `//` é a divisão inteira: `1997 // 10` dá `199`, e `199 * 10` volta para `1990`.
>
> 👀 Repare que a década de **1970** não aparece: nenhum desenho estreou nela. No gráfico de linha, a linha vai "pular" de 1960 para 1980.

---

### 📊 Parte 4: Visualização com Matplotlib

Agora cada gráfico **lê o CSV** que geramos na Parte 3.

| Quero mostrar... | Gráfico | Função |
| --- | --- | --- |
| Partes de um todo | Pizza | `ax.pie()` |
| Evolução no tempo | Linha | `ax.plot()` |

**4.1 Preparar o arquivo de visualização**

A visualização fica em **outro arquivo** (ex.: `src/visu.py`), então ele precisa dos seus próprios imports e da pasta `saida`:

```python
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

saida = Path("saida")
saida.mkdir(exist_ok=True)
```

> ⚠️ Rode a Parte 3 **antes**: é ela que cria os CSVs que este arquivo vai ler.

**4.2 🥧 Pizza: personagens por desenho** *(usa `02_personagens_por_desenho.csv`)*

Todo gráfico com Matplotlib segue os mesmos passos: **ler os dados → criar a figura → desenhar → caprichar → salvar e mostrar**.

```python
# 1. Ler os dados
por_desenho = pd.read_csv(saida / "02_personagens_por_desenho.csv", index_col="desenho")

# 2. Preparar as fatias
fatias = por_desenho["percentual"].head(5)                    # os 5 maiores
fatias["Outros"] = por_desenho["percentual"].iloc[5:].sum()   # o resto vira uma fatia só

# 3. Criar a figura
fig, ax = plt.subplots(figsize=(8, 8))

# 4. Desenhar a pizza
ax.pie(fatias, labels=fatias.index, autopct="%1.1f%%", startangle=90)

# 5. Caprichar
ax.set_title("Personagens por desenho")
fig.tight_layout()

# 6. Salvar e mostrar
fig.savefig(saida / "grafico_01_pizza_desenhos.png")
plt.show()
```

**O que cada parte faz:**

| Código | O que faz |
| --- | --- |
| `pd.read_csv(..., index_col="desenho")` | Lê o CSV e usa a coluna `desenho` como **índice**: o nome de cada desenho vira o rótulo da linha |
| `por_desenho["percentual"].head(5)` | Pega a coluna `percentual` e fica só com as **5 primeiras** linhas. O CSV já está ordenado do maior para o menor, então são os 5 desenhos com mais personagens |
| `.iloc[5:].sum()` | Pega da 6ª linha **até o fim** e soma tudo. O resultado vira uma nova fatia chamada `"Outros"` |
| `plt.subplots(figsize=(8, 8))` | Cria a **figura** (`fig`, a janela/imagem inteira) e os **eixos** (`ax`, a área onde o gráfico é desenhado). `figsize` é o tamanho em polegadas: largura e altura iguais deixam a pizza redonda |
| `ax.pie(fatias, ...)` | Desenha a pizza. Cada valor de `fatias` vira uma fatia, proporcional ao seu tamanho |
| `labels=fatias.index` | Escreve o **nome do desenho** ao lado de cada fatia |
| `autopct="%1.1f%%"` | Escreve o **percentual** dentro da fatia, com 1 casa decimal (`11.1%`). O `%%` no final é o jeito de escrever o símbolo `%` |
| `startangle=90` | Começa a primeira fatia **no topo** (90°), em vez de na direita |
| `ax.set_title(...)` | Coloca o **título** em cima do gráfico |
| `fig.tight_layout()` | Ajusta as margens para nenhum texto ficar cortado (sem ele, "Avatar: A Lenda de Aang" sai pela borda) |
| `fig.savefig(...)` | Salva o gráfico como imagem `.png` na pasta `saida` |
| `plt.show()` | Abre uma **janela** com o gráfico |

> 💡 São 20 desenhos: 20 fatias ficariam ilegíveis. Por isso mostramos os 5 maiores e juntamos o resto em **"Outros"**.

**4.3 📈 Linha: estreias por década** *(usa `03_estreias_por_decada.csv`)*

Os passos são os mesmos da pizza; muda só a função que desenha.

```python
# 1. Ler os dados
estreias = pd.read_csv(saida / "03_estreias_por_decada.csv")

# 2. Criar a figura
fig, ax = plt.subplots(figsize=(9, 5))

# 3. Desenhar a linha
ax.plot(estreias["decada"], estreias["desenhos"], marker="o")

# 4. Caprichar
ax.set_title("Desenhos que estrearam em cada década")
ax.set_xlabel("Década")
ax.set_ylabel("Desenhos")
fig.tight_layout()

# 5. Salvar e mostrar
fig.savefig(saida / "grafico_02_linha_decadas.png")
plt.show()
```

**O que cada parte faz:**

| Código | O que faz |
| --- | --- |
| `pd.read_csv(...)` | Lê o CSV. Aqui não precisamos de `index_col`: vamos usar as duas colunas, `decada` e `desenhos`, diretamente |
| `plt.subplots(figsize=(9, 5))` | Cria a figura e os eixos. Mais larga que alta, porque o tempo corre da esquerda para a direita |
| `ax.plot(x, y, ...)` | Desenha a linha. O 1º argumento vai no **eixo X** (horizontal: as décadas) e o 2º no **eixo Y** (vertical: quantos desenhos) |
| `marker="o"` | Marca cada ponto com uma **bolinha**, para ver onde estão os dados de verdade |
| `ax.set_xlabel(...)` / `ax.set_ylabel(...)` | Dão nome aos eixos X e Y. Sem eles, quem olha o gráfico não sabe o que os números significam |
| `set_title`, `tight_layout`, `savefig`, `show` | Igual à pizza |

> 👀 Entre 1960 e 1980 a linha segue reta: não existe ponto em 1970 porque nenhum desenho estreou nessa década.

> 💾 Chame `savefig()` **antes** de `plt.show()`; depois de fechar a janela, a imagem pode ser salva em branco.
>
> ☁️ **No Codespaces**, o `plt.show()` não abre janela: veja o gráfico clicando no `.png` dentro da pasta `saida/`.

🏆 **Desafio final: quem são os 5 personagens com o maior IMC?**

O IMC (Índice de Massa Corporal) é calculado assim:

```
IMC = peso (kg) / altura (m)²
```

1. **Transformação:** a partir do `01_limpo.csv`, crie uma coluna `imc`, pegue os **5 maiores** e salve em `04_top5_imc.csv`.
2. **Visualização:** leia esse CSV e faça um gráfico comparando o IMC dos 5 personagens.

> 💡 Dicas: em Python, `**` é potência (`2 ** 2` dá `4`). Para achar os 5 maiores, ordene com `sort_values(..., ascending=False)` e pegue o começo com `head()`. Para comparar valores entre personagens, experimente as barras horizontais: `ax.barh()`.

---

## 🧠 Cola rápida (cheat sheet)

| 🎯 Ação | ⌨️ Comando |
| --- | --- |
| 🔌 Desativar o ambiente virtual | `deactivate` |
| 📋 Ver os pacotes instalados | `pip list` |
| 💾 Salvar as dependências em um arquivo | `pip freeze > requirements.txt` |
| 📥 Instalar a partir do arquivo | `pip install -r requirements.txt` |

## 💡 Dicas úteis

- 🔁 **Sempre ative o `.venv`** (etapa 4️⃣) ao abrir um novo terminal para trabalhar no projeto.
- 🧩 **No VS Code**, use `Ctrl+Shift+P` → *Python: Select Interpreter* e escolha o interpretador que está dentro de `.venv`.
- 🚫 A pasta `.venv` **não deve ser enviada ao Git**. Adicione-a ao `.gitignore`:

  ```bash
  echo ".venv/" >> .gitignore
  ```

---

*Feito com 💙 e 🐼 para o Mini-curso de Pandas*
