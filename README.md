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


### Escopo

O projeto cobre a violência contra a mulher em diferentes momentos: da violência relatada em inquéritos domiciliares - que muitas vezes nunca chega a virar denúncia - até o desfecho fatal, passando pelos atendimentos em serviços de saúde e pela tramitação no Judiciário.

O feminicídio está contemplado, mas como desfecho de um percurso mais amplo. No recorte judicial mais abrangente do dataset, ele corresponde a cerca de 1% dos registros; os demais são as violências que o antecedem, e cuja documentação permite estudar a escalada e os pontos de intervenção.

| Momento da trajetória | Fonte |
|---|---|
| Violência autorreferida, com ou sem denúncia | DataSenado, PNS/IBGE |
| Atendimento em serviço de saúde | SINAN/DATASUS |
| Medida protetiva concedida | DataJud/CNJ |
| Descumprimento de medida protetiva | DataJud/CNJ |
| Violência de gênero tipificada (lesão, psicológica, perseguição) | DataJud/CNJ |
| Óbito por agressão | SIM/DATASUS |

Mais detalhes em [github.com/rafa-trindade/flor-de-aco-foundation](https://github.com/rafa-trindade/flor-de-aco).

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
 
## Estrutura do Projeto

```
flor-de-aco/
│
├── README.md                        # apresentação e guia principal do projeto
├── CHANGELOG.md                     # histórico de mudanças do dataset e do repositório
├── LICENSE                          # licença MIT
├── .gitignore                       # arquivos e pastas ignorados pelo git
├── requirements.txt                 # dependências base do projeto
│
├── data/                                                 # dados baixados do Kaggle (ignorado pelo git)
│   ├── flor-de-aco-metadados.csv                         # arquivo de metadados na raiz
│   ├── datajud/
│   │   ├── datajud_contexto_domestico.parquet            # + marcadores transversais de violência doméstica
│   │   ├── datajud_feminicidio.parquet                   # recorte estrito: assunto Feminicídio
│   │   └── datajud_violencia_genero.parquet              # + lesão, psicológica, perseguição, protetiva
│   ├── datasen/
│   │   ├── pn_violencia_domestica_{ano}.parquet          # uma base por rodada (2005-2023)
│   ├── datasus_sim/
│   │   └── proxy_sim_feminicidio.parquet                 # óbitos femininos por agressão (CID-10 X85-Y09)
│   ├── datasus_sinan/
│   │   └── sinan_violencia_mulher.parquet                # notificações de violência não fatal
│   ├── ibge/
│   │   ├── pns_proxy_violencia_desconhecido_2013.parquet # por pessoa desconhecida (bloco O025)
│   │   ├── pns_violencia_domestica_2013.parquet          # violência por pessoa conhecida (bloco O037)
│   │   └── pns_violencia_domestica_2019.parquet          # edição 2019
│   └── macroregiao/
│       └── geo_macroregiao.parquet                       # municípios, macrorregiões de saúde e coordenadas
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

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE) para mais informações.

---

*Dados contra o Feminicídio 🌸*

Apoio: **[PoD Academy](https://www.linkedin.com/school/academy-pod/)**