# 🌸 Meu Estudo - Flor de Aço

> Copie esta pasta, renomeie para `sandbox/seu_nome/` e preencha as seções abaixo.

---

## Identificação

| Campo | |
|---|---|
| **Pesquisador** | Seu nome aqui |
| **Contato** | E-mail ou GitHub |
| **Tipo de estudo** | EDA / Modelagem / Ambos |
| **Status** | Em andamento / Concluído |

---

## Pergunta de Pesquisa

> Qual questão você quer responder com os dados?

_Escreva aqui sua pergunta principal._

---

## Como usar esta pasta

### 1. Copie o template

```bash
# substitua pelo seu nome
cp -r sandbox/_template sandbox/nome_sobrenome

# exemplo
cp -r sandbox/_template sandbox/rafael_trindade
```
### 2. Configure o ambiente

Execute o script de setup na raiz do repositório:

```bash
# Windows
python setup/setup.py

# Linux/Mac
python3 setup/setup.py
```

### 3. Baixe os dados

```bash
python setup/kaggle_download.py
```

Os dados serão salvos em `data/` na raiz do repositório.

### 4. Abra os notebooks

| Notebook | Descrição |
|---|---|
| `exploracao.ipynb` | Análise exploratória dos dados |
| `modelagem.ipynb` | Modelagem estatística e machine learning |

> Trabalhe apenas dentro da sua pasta em `sandbox/seu_nome/`. Não edite arquivos de outros pesquisadores.

---

## Dependências adicionais

Se o seu estudo precisar de bibliotecas além do `requirements.txt` base, liste aqui:

```txt
# exemplo
geopandas==0.14.0
statsmodels==0.14.1
```

---

## Resultados e Conclusões

_Preencha ao final do estudo. Resumo dos principais achados._

---

## Referências

_Liste fontes, artigos ou documentos consultados._

---

*Este estudo faz parte do projeto [Flor de Aço](https://github.com/rafa-trindade/flor-de-aco).*