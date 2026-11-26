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
| 4️⃣ | 📊 Visualização: filtrar e criar gráficos com Matplotlib | ⬜ |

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
print(df.loc[0, "nome"])              # pelo rótulo
print(df.iloc[0:3, 0:4])              # pela posição
print(df[df["idade"] < 12])           # por uma condição
print(df.sort_values("ano_estreia"))  # ordenado
```

🔎 **Para discutir em aula:**

- Por que `idade` é `float64` se as idades são números inteiros? *(dica: `NaN`)*
- **74 dos 151** personagens não têm idade. Dá para confiar na média?
- O peso médio é cerca de **77 kg**, mas a mediana é **40 kg**. Quem está puxando a média para cima?

---

### 🔄 Parte 3: Transformação

```
                                     ┌──▶ 🥧 02_personagens_por_desenho.csv
  📄 CSV original ──▶ 🧹 limpar ─────┼──▶ 📈 03_estreias_por_decada.csv
                         │           └──▶ 📦 04_idades.csv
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
limpo = df.copy()                                          # preserva o original
limpo = limpo.drop_duplicates()
limpo = limpo.rename(columns={"estudio_canal": "estudio"})
limpo["nome"] = limpo["nome"].str.strip()                  # tira espaços sobrando
limpo = limpo.dropna()                                     # remove quem tem QUALQUER valor ausente
limpo["idade"] = limpo["idade"].astype("int64")            # sem NaN, a idade pode virar inteiro

limpo.to_csv(saida / "01_limpo.csv", index=False)
print(limpo.shape)   # (72, 15)
```

> ⚠️ O `dropna()` sem `subset` tira a linha inteira se **qualquer** coluna estiver vazia: de **151** sobram **72** personagens (a maioria cai por falta de `idade`). Decidir **o que fazer com os ausentes** faz parte da análise: aqui escolhemos ter dados completos, mesmo perdendo mais da metade.
>
> 🔁 O `dropna()` **não altera** o DataFrame: ele devolve um novo. Por isso o `limpo = limpo.dropna()`.

**3.3 🥧 Personagens por desenho → `02_personagens_por_desenho.csv`** *(para o gráfico de pizza)*

```python
por_desenho = (
    limpo["desenho"]
    .value_counts()                        # quantos personagens cada desenho tem
    .rename_axis("desenho")                # nome da coluna que vem do índice
    .reset_index(name="personagens")       # Series -> DataFrame
)
por_desenho["percentual"] = (por_desenho["personagens"] / por_desenho["personagens"].sum() * 100).round(1)

por_desenho.to_csv(saida / "02_personagens_por_desenho.csv", index=False)
print(por_desenho.head())
```

```
                   desenho  personagens  percentual
0              Os Simpsons            8        11.1
1                   Naruto            6         8.3
2  Avatar: A Lenda de Aang            6         8.3
```

> 💡 São 20 desenhos, muita fatia para uma pizza. Uma saída comum é manter o top 5 e juntar o resto em **"Outros"**.

**3.4 📈 Estreias por década → `03_estreias_por_decada.csv`** *(para o gráfico de linha)*

```python
# Um desenho tem vários personagens: contamos cada desenho uma vez só
desenhos = limpo.drop_duplicates(subset="desenho").copy()
desenhos["decada"] = desenhos["ano_estreia"] // 10 * 10     # 1997 -> 1990

todas = range(desenhos["decada"].min(), desenhos["decada"].max() + 10, 10)
estreias = (
    desenhos["decada"]
    .value_counts()
    .reindex(todas, fill_value=0)          # inclui décadas sem estreia (ex.: 1970 = 0)
    .rename_axis("decada")
    .reset_index(name="desenhos")
)

estreias.to_csv(saida / "03_estreias_por_decada.csv", index=False)
print(estreias)
```

> 🤔 Sem o `reindex`, a década de 1970 simplesmente sumiria da tabela e a linha do gráfico "pularia" de 1960 para 1980.

**3.5 📦 Idades → `04_idades.csv`** *(para histograma / boxplot)*

```python
idades = limpo[["nome", "desenho", "especie", "idade"]].sort_values("idade")
idades["faixa_etaria"] = pd.cut(
    idades["idade"],
    bins=[0, 12, 17, 59, float("inf")],
    labels=["Criança", "Adolescente", "Adulto", "Idoso"],
)

idades.to_csv(saida / "04_idades.csv", index=False)
print(idades["idade"].describe().round(1))
print(idades["faixa_etaria"].value_counts(sort=False))
```

> 🧛 A mediana é **12 anos**, mas a máxima é **1043** (Rei Gelado) e a Marceline tem **1000**. Num boxplot eles aparecem como *outliers*; num histograma, espremem todo o resto. Experimente filtrar `idades[idades["idade"] <= 100]`.

✏️ **Desafio:** gere um `05_viloes.csv` só com os vilões, do mais alto para o mais baixo.

---

### 📊 Parte 4: Visualização com Matplotlib

| Quero mostrar... | Gráfico | Função |
| --- | --- | --- |
| Comparação entre categorias | Barras | `ax.bar()` / `ax.barh()` |
| Distribuição de valores | Histograma | `ax.hist()` |
| Relação entre dois números | Dispersão | `ax.scatter()` |
| Evolução no tempo | Linha | `ax.plot()` |

**4.1 Barras: quais desenhos têm mais personagens?**

```python
import matplotlib.pyplot as plt

top10 = df["desenho"].value_counts().head(10).sort_values()

fig, ax = plt.subplots(figsize=(9, 5))
barras = ax.barh(top10.index, top10.values, color="steelblue")
ax.bar_label(barras, padding=3)
ax.set_title("Top 10 desenhos com mais personagens")
ax.set_xlabel("Personagens")
fig.tight_layout()
fig.savefig(saida / "grafico_01_top_desenhos.png")
plt.show()
```

**4.2 Histograma: qual é a altura dos humanos?**

```python
humanos = limpo[limpo["especie"] == "Humano"]

fig, ax = plt.subplots(figsize=(9, 5))
ax.hist(humanos["altura_cm"], bins=15, color="seagreen", edgecolor="white")
ax.axvline(humanos["altura_cm"].median(), color="black", linestyle="--", label="Mediana")
ax.set_title("Distribuição da altura dos personagens humanos")
ax.set_xlabel("Altura (cm)")
ax.set_ylabel("Personagens")
ax.legend()
fig.tight_layout()
fig.savefig(saida / "grafico_02_altura_humanos.png")
plt.show()
```

**4.3 Dispersão: quem é mais alto pesa mais?**

```python
# Sem o filtro, o Appa (4500 kg) espremeria todos os outros pontos
filtrado = limpo[limpo["peso_kg"] <= 150]

fig, ax = plt.subplots(figsize=(9, 5))
for papel, grupo in filtrado.groupby("papel"):
    ax.scatter(grupo["altura_cm"], grupo["peso_kg"], label=papel, alpha=0.7)
ax.set_title("Altura x peso (personagens de até 150 kg)")
ax.set_xlabel("Altura (cm)")
ax.set_ylabel("Peso (kg)")
ax.legend(title="Papel")
fig.tight_layout()
fig.savefig(saida / "grafico_03_altura_peso.png")
plt.show()
```

**4.4 Linha: quantos desenhos estrearam por década?**

```python
# Um desenho tem vários personagens: contamos cada desenho uma vez só
desenhos = df.drop_duplicates(subset="desenho")
decadas = desenhos["ano_estreia"] // 10 * 10
todas = range(decadas.min(), decadas.max() + 10, 10)
por_decada = decadas.value_counts().reindex(todas, fill_value=0)

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(por_decada.index, por_decada.values, marker="o", color="darkorange")
ax.set_title("Desenhos do dataset por década de estreia")
ax.set_xlabel("Década")
ax.set_ylabel("Desenhos")
ax.set_xticks(por_decada.index)
ax.set_ylim(bottom=0)
fig.tight_layout()
fig.savefig(saida / "grafico_04_decadas.png")
plt.show()
```

**4.5 Barras agrupadas: quem tem poderes?**

```python
# & significa "e"; cada condição precisa dos seus parênteses
modernos = df[(df["ano_estreia"] >= 1980) & (df["pais_origem"].isin(["EUA", "Japão"]))]
tabela = pd.crosstab(modernos["papel"], modernos["tem_poderes"])
tabela = tabela.rename(columns={True: "Com poderes", False: "Sem poderes"})

ax = tabela.plot(kind="bar", figsize=(9, 5), rot=0)  # o pandas usa o Matplotlib por baixo
ax.set_title("Poderes por papel (EUA e Japão, a partir de 1980)")
ax.set_xlabel("Papel")
ax.set_ylabel("Personagens")
ax.legend(title="")
ax.figure.tight_layout()
ax.figure.savefig(saida / "grafico_05_poderes.png")
plt.show()
```

> 💾 Chame `savefig()` **antes** de `plt.show()`; depois de fechar a janela, a imagem pode ser salva em branco.

🏆 **Desafio final:** escolha uma pergunta sobre os dados, filtre o DataFrame e responda com um gráfico. Ideias:

- Quais cores são mais usadas em vilões?
- Qual país tem mais personagens com poderes?
- Os protagonistas são mais jovens que os coadjuvantes?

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
