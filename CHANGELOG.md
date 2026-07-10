# 📝 Changelog

Todas as mudanças relevantes do dataset e do repositório são documentadas aqui.

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).
As datas seguem o histórico real de commits dos repositórios
[flor-de-aco](https://github.com/rafa-trindade/flor-de-aco) (pesquisa/consumo) e
[flor-de-aco-foundation](https://github.com/rafa-trindade/flor-de-aco-foundation) (pipeline).

---

## [2026-07-10] - `flor-de-aco` + `flor-de-aco-foundation`

### Added
- Nova fonte **Sinesp/MJSP** (`mjsp/`) no pipeline: Base de Dados VDE
  (Validador de Dados Estatísticos), abrangência nacional por UF.
  - `feminicidio_ocorrencias_uf.csv` e `feminicidio_vitimas_uf.csv`: filtro
    explícito pelo indicador oficial "Feminicídio". **Vazios por enquanto** -
    o MJSP ainda não publicou esse indicador nos arquivos abertos, apesar de
    ser um dos 28 indicadores oficiais do Sinesp VDE. O pipeline já está
    pronto para populá-los automaticamente assim que isso mudar.
  - `mvi_feminina_vitimas_uf_proxy.csv`: proxy declarado (Homicídio Doloso +
    vítima do sexo feminino), com ressalva metodológica de que **não
    equivale** ao indicador oficial de feminicídio (Lei 13.104/2015).
- `scripts/extract/mjsp/` e `scripts/process/mjsp/` no `flor-de-aco-foundation`.
- Pasta `processed/mjsp` incluída no upload automático para o Kaggle
  (`scripts/kaggle/load_to_kaggle.py`).
- `openpyxl` adicionado ao `requirements.txt` do `flor-de-aco-foundation`
  (necessário para o pandas ler os `.xlsx` do Sinesp/MJSP).
- Seção "Fontes de Dados" no `README.md` deste repositório.
- Tabela "Fontes dos Dados" preenchida em `docs/referencias.md` (estava vazia
  desde a criação do arquivo).
- `docs/dicionario_variaveis.md` preenchido por completo, cobrindo as 5
  fontes do dataset (`mjsp`, `datasus_sim`, `ibge`, `datasen`,
  `macroregiao`) - estava com 0 bytes desde a criação do arquivo.
- Detalhamento da estrutura de `data/` (subpastas por fonte) no `README.md`.
- Este `CHANGELOG.md`.

### Fixed
- URL do CSV de `macrorregiao_de_saude` corrigida no script de extract. A
  fonte antiga (`arquivosdadosabertos.saude.gov.br/dados/dbgeral/...`) foi
  descontinuada; migrada para o S3 do CKAN
  (`s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/dbgeral/...`).

### Pending
- Rodada 2025 do DataSenado (11ª edição, ~21.6 mil entrevistas): aguardando
  publicação dos microdados abertos pelo Instituto DataSenado - o relatório
  em PDF já saiu (27/nov/2025), mas os CSVs ainda não apareceram no painel
  de dados abertos. Incorporação continua manual (rodadas bienais, baixo
  volume de atualização).

---

## [2026-07-02] - `flor-de-aco`

### Changed
- Ajustes no `README.md` principal.

---

## [2026-06-26]

### Changed
- Reestruturação de configuração e documentação em ambos os repositórios
  (`flor-de-aco` e `flor-de-aco-foundation`).

---

## [2026-03-29] - `flor-de-aco-foundation`: pipeline inicial

### Added
- Estrutura de armazenamento de dados (`data/landing/`, `data/processed/`).
- Script de ingestão de Dados Abertos do Ministério da Saúde
  (macrorregião de saúde).
- Script de ingestão de dados do DATASUS (SIM, via FTP).
- Etapa de processamento (`scripts/process/`).
- Etapa de carga (`scripts/load/`).
- Integração com Kaggle (`scripts/kaggle/`) para publicação do dataset.
- Documentação base do pipeline.

---

## [2026-03-20] - `flor-de-aco`: lançamento do repositório de pesquisa

### Added
- `README.md` principal do projeto, licença MIT, `requirements.txt` base.
- `setup/setup.py` e `setup/kaggle_download.py` para configuração de
  ambiente e download automatizado do dataset.
- Template de sandbox (`sandbox/_template/`) para novos pesquisadores.
- Guia de submissão de estudos (`estudos/README.md`).
- Esqueleto de documentação: `docs/dicionario_variaveis.md` e
  `docs/referencias.md` (ambos criados vazios, preenchidos apenas em
  "Não lançado" acima).

---

*Datas anteriores a esta entrada não estão disponíveis nos históricos dos
repositórios. Para o changelog completo por commit, veja
[flor-de-aco](https://github.com/rafa-trindade/flor-de-aco/commits/main/) e
[flor-de-aco-foundation](https://github.com/rafa-trindade/flor-de-aco-foundation/commits/main/).*