![header](docs/images/fem-banner.png)

[![License: MIT](https://img.shields.io/badge/License-MIT-c8607a?labelColor=1a0d12)](LICENSE)
[![Kaggle](https://img.shields.io/badge/Dataset-Kaggle-e8a0b0?labelColor=7a2d45&logo=kaggle&logoColor=e8a0b0)](https://www.kaggle.com/datasets/rafatrindade/feminicidio-br)
[![GitHub Stars](https://img.shields.io/github/stars/rafa-trindade/flor-de-aco?style=flat&labelColor=1a0d12&color=7a2d45)](https://github.com/rafa-trindade/flor-de-aco)

## Sobre o Projeto

**Flor de Aço** nasceu da necessidade de transformar dados dispersos sobre violência de gênero em um recurso estruturado, comparável e pronto para análise - porque entender a escala do problema é o primeiro passo para enfrentá-lo.

Inicialmente idealizado por **[Gabrielle Urcioli](https://www.linkedin.com/in/gabrielle-urcioli/)** e **[Rafael Trindade](https://www.linkedin.com/in/rafatrindade/)**, o projeto reúne uma série histórica de dados sobre feminicídio - cuidadosamente curados, padronizados e documentados - e oferece uma estrutura pronta para que pesquisadores, cientistas de dados e profissionais possam conduzir seus próprios estudos de forma organizada e reproduzível.

O dataset original está disponível no [Kaggle](https://www.kaggle.com/datasets/rafatrindade/feminicidio-br) e cobre diferentes manifestações da violência contra mulheres: desde registros policiais até óbitos por causas externas, com informações sobre perfis das vítimas, contextos, padrões territoriais e dinâmicas dos registros.

O objetivo de longo prazo é consolidar os estudos aqui produzidos em um painel público e interativo - um instrumento de monitoramento, conscientização e enfrentamento da violência contra mulheres no Brasil.

---

## Fontes de Dados
 
O dataset reúne 5 fontes públicas, harmonizadas e prontas para análise:
 
| Fonte | O que traz |
|---|---|
| **DataSenado** | Percepção/vivência de violência doméstica, rodadas bienais 2005–2025 |
| **SIM/DATASUS** | Óbitos femininos por causas externas (proxy de feminicídio), série desde 1996 |
| **PNS/IBGE** | Mulheres vítimas de violência (física, psicológica, sexual), 2013 e 2019 |
| **Sinesp/MJSP** | Indicadores de segurança pública por UF, incl. feminicídio (quando publicado) |
| **Macrorregião de Saúde** | Base auxiliar de geolocalização municipal (Ministério da Saúde) |
 
> Detalhes de cada fonte (descrição, período, ressalvas metodológicas) em [docs/referencias.md](docs/referencias.md). Colunas de cada arquivo em [docs/dicionario_variaveis.md](docs/dicionario_variaveis.md).
 
---
 
```
flor-de-aco/
│
├── README.md                        # apresentação e guia principal do projeto
├── CHANGELOG.md                     # histórico de mudanças do dataset e do repositório
├── LICENSE                          # licença MIT
├── .gitignore                       # arquivos e pastas ignorados pelo git
├── requirements.txt                 # dependências base do projeto
│
├── data/                            # dados baixados do Kaggle (ignorado pelo git)
│   ├── mjsp/                         # Sinesp/MJSP - feminicídio e proxy de MVI feminina
│   ├── datasen/                      # DataSenado - violência doméstica declarada
│   │   ├── raw/                      # microdados brutos por rodada
│   │   └── dict/                     # dicionários oficiais por rodada
│   ├── datasus_sim/                  # SIM/DATASUS - óbitos femininos (proxy de feminicídio)
│   ├── ibge/                         # PNS/IBGE - mulheres vítimas de violência
│   │   └── raw/                      # microdados brutos de posição fixa
│   └── macroregiao/                  # base auxiliar de geolocalização municipal
│
├── setup/
│   ├── setup.py                     # configura o ambiente virtual automaticamente
│   ├── kaggle_download.py           # baixa o dataset e salva em data/
│   └── kaggle_setup.md              # instruções para configurar credenciais do Kaggle
│
├── docs/
│   ├── dicionario_variaveis.md      # descrição das variáveis do dataset
│   └── referencias.md               # fontes, legislação e leituras de referência
│
├── sandbox/
│   └── _template/                   # copie esta pasta para iniciar seu estudo
│       ├── README.md                # guia de uso e identificação do estudo
│       ├── exploracao.ipynb         # notebook de análise exploratória
│       └── modelagem.ipynb          # notebook de modelagem e machine learning
│
└── estudos/
    └── README.md                    # guia de submissão de estudos concluídos
```

---

## Como Começar

### 1. Clone o Repositório

```bash
git clone https://github.com/rafa-trindade/flor-de-aco.git
cd flor-de-aco
```

---

### 2. Configure o Ambiente

```bash
python setup/setup.py
```

O script detecta seu sistema operacional (Windows, Linux ou Mac) e cria automaticamente o ambiente virtual com todas as dependências.

---

### 3. Baixe os Dados

```bash
python setup/kaggle_download.py
```

> Você precisa ter uma conta no Kaggle e o arquivo `kaggle.json` configurado. Veja as instruções em [setup/kaggle_setup.md](setup/kaggle_setup.md).

---

### 4. Inicie seu Estudo

Copie o template para sua pasta:
```bash
# substitua pelo seu nome
cp -r sandbox/_template sandbox/nome_sobrenome

# exemplo
cp -r sandbox/_template sandbox/rafael_trindade
```

Abra os notebooks e comece:

| Notebook | Descrição |
|---|---|
| `exploracao.ipynb` | Análise exploratória dos dados |
| `modelagem.ipynb` | Modelagem estatística e machine learning |

> Artefatos adicionais podem ser incluídos livremente na sua pasta. Evite versionar arquivos grandes - modelos treinados e dados derivados não devem ser commitados.

---

## Submetendo um Estudo

Quando seu estudo estiver concluído, veja o guia completo em [estudos/README.md](estudos/README.md).

O fluxo resumido é:

1. Finalize e valide seus notebooks/artefatos em `sandbox/seu_nome/`
2. Mova para `estudos/seu_nome/`
3. Faça o commit com o padrão:
```
   feat: adiciona estudo de seu_nome - título do estudo
```
4. Abra um Pull Request com o título `[Estudo] Título do seu estudo`

---

## Sugerindo novas Bases de Dados

Conhece uma fonte de dados relevante que deveria integrar o dataset?

**Abra uma Issue** com o template abaixo:

```
Título: [Nova Base] Nome da fonte

- Fonte: nome da instituição ou portal
- URL: link de acesso
- Cobertura: período e abrangência geográfica
- Descrição: o que essa base adiciona ao dataset atual
- Formato: CSV / Excel / API / outro
```

Toda sugestão será avaliada considerando qualidade, confiabilidade da fonte e compatibilidade com os dados existentes.

---

## Documentação

- [Dicionário de variáveis](docs/dicionario_variaveis.md)
- [Referências e fontes](docs/referencias.md)
- [Changelog](CHANGELOG.md)


---

## Contribuindo

Contribuições são bem-vindas. Para estudos, siga o fluxo da seção acima. Para melhorias na estrutura do repositório, scripts ou documentação, abra uma Issue ou Pull Request diretamente.

---

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE) para mais informações.

---

*Dados contra o Feminicídio 🌸*

Apoio: **[PoD Academy](https://www.linkedin.com/school/academy-pod/)**