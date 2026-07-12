# 📝 Changelog

Todas as mudanças relevantes do dataset e do repositório são documentadas aqui.

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).
As datas seguem o histórico real de commits dos repositórios
[flor-de-aco](https://github.com/rafa-trindade/flor-de-aco) (pesquisa/consumo) e
[flor-de-aco-foundation](https://github.com/rafa-trindade/flor-de-aco-foundation) (pipeline).

---

## [2026-07-11] - `flor-de-aco-foundation`: orquestração e resiliência do pipeline

### Added
- `scripts/common/paths.py`: `BASE_DIR`/`DATA_DIR`/`LANDING_DIR`/`PROCESSED_DIR`
  centralizados. Antes, cada fonte redefinia esses caminhos do zero no
  próprio `base_*.py`.
- `scripts/config/fontes.py`: registro central de todas as fontes do
  pipeline (extract, process, mapeamento para o Kaggle, notas). Adicionar
  uma fonte nova deixa de exigir editar `load_to_kaggle.py` manualmente.
- `run_all.py`: orquestrador do pipeline na raiz do projeto.
  - `python3 run_all.py` roda extract + process de todas as fontes
    automáticas em sequência; `--only <fonte>` roda uma só;
    `--process-only` pula o extract. Fontes manuais (DataSenado,
    PNS/IBGE) são avisadas em vez de quebrar a execução.
  - `--force-load` / `--no-load`: controle explícito sobre rodar ou não
    `load_to_bucket.py`/`load_to_kaggle.py` no final da execução.
- `scripts/common/exit_codes.py`: contrato de 3 estados para scripts de
  extract -- `SUCESSO` (dado novo), `SEM_NOVIDADE` (nada mudou, não é
  erro) e `ERRO`. Implementado no SIM (o único com process caro:
  conversão `.dbc` -> `.parquet` -> CSV via DuckDB) e no
  `load_to_bucket.py`.

### Changed
- `scripts/extract/dados_abertos/` renomeado para `scripts/extract/macroregiao/`
  (e o equivalente em `scripts/process/`) -- a pasta continha só o fetch de
  macrorregião de saúde, o nome genérico gerava ambiguidade. Nenhum dado
  em `data/` foi movido, só código.
- `scripts/extract/datasus/base_ftp.py`: correção de PASV atrás de
  NAT/load balancer (ignora o IP devolvido pelo servidor, usa o host da
  conexão de controle), logging estruturado com timestamp/tipo de
  exceção, backoff exponencial com jitter no lugar de espera fixa, e
  agora também distingue "arquivo já completo" (SKIP) de "baixei algo de
  fato" -- necessário pro contrato de 3 estados funcionar. Não adiciona
  dependências novas (só biblioteca padrão do Python).
- `scripts/kaggle/load_to_kaggle.py`: `FONTES_PARA_ENVIAR` agora é
  derivado de `scripts/config/fontes.py` em vez de lista hardcoded
  (também corrige: a pasta `mjsp` estava faltando na lista anterior).
- `run_all.py`/`load_to_bucket.py`/`load_to_kaggle.py` só publicam
  (upload pro MinIO + nova versão no Kaggle) quando pelo menos uma fonte
  automática relatou dado novo de verdade nesta execução -- evita criar
  uma versão nova no Kaggle toda vez que o pipeline roda sem nenhuma
  mudança real.

### Fixed
- `fetch_sim_causas_externas.py`: `OUTPUT_DIR` passou de string de
  caminho relativo solta para `LANDING_DIR` central, consistente com o
  resto do projeto.
- **Bug real no orquestrador**: `run_all.py` usava
  `importlib.import_module()` + checava `hasattr(mod, "main")` para
  decidir se rodava um script. Três scripts do projeto não expõem
  `main()` (só têm código sob `if __name__ == "__main__":`) --
  `fetch_sim_causas_externas.py`, `process_sim_feminicidio.py` e
  `process_violencia_domestica_pnvd.py`. Nesses casos o extract/process
  era **pulado silenciosamente**, sem nenhum erro ou aviso -- o resumo
  final mostrava `✔` mesmo sem nada ter rodado de verdade. Corrigido
  trocando para `runpy.run_module(..., run_name="__main__")`, que executa
  o bloco `__main__` de qualquer jeito que o script esteja escrito.
  Descoberto ao rodar `run_all.py --only datasus_sim` e comparar com
  `python -m scripts.extract.datasus.fetch_sim_causas_externas` direto.
- `load_to_bucket.py`: `exit(1)` quando não havia nada novo pra enviar
  era tratado como erro (mesma classe de bug do SIM). Alinhado ao
  contrato de 3 estados.

---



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