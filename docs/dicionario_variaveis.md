# 📑 Dicionário de Variáveis

Descrição das colunas de cada base do dataset, organizadas por pasta/fonte
(mesma estrutura publicada no Kaggle e gerada pelo pipeline em
[flor-de-aco-foundation](https://github.com/rafa-trindade/flor-de-aco-foundation)).

Cada seção indica a granularidade da base, as colunas e uma nota de
proveniência (o que a base representa e qualquer ressalva de metodologia).

---

## `mjsp/` - Sinesp/MJSP (Validador de Dados Estatísticos - VDE)

**Fonte:** Secretaria Nacional de Segurança Pública (Senasp/MJSP), Base de Dados VDE (2015–atual).
**Granularidade:** UF / Ano / Mês.

### `feminicidio_ocorrencias_uf.csv` e `feminicidio_vitimas_uf.csv`

Filtro **explícito** por `Tipo Crime = Feminicídio`, direto do indicador oficial do Sinesp VDE.

> ⚠️ Atualmente vazios: o indicador de feminicídio ainda não é publicado
> pelo MJSP nos arquivos abertos disponíveis, apesar de ser um dos 28
> indicadores oficiais do Sinesp VDE. O pipeline já está pronto para
> popular esses arquivos automaticamente assim que o dado for publicado.

| Coluna | Tipo | Descrição |
|---|---|---|
| `UF` | texto | Unidade da Federação |
| `Tipo Crime` | texto | Categoria do indicador (aqui, sempre "Feminicídio") |
| `Ano` | inteiro | Ano de referência |
| `Mês` | inteiro | Mês de referência |
| `Ocorrências` *(apenas no arquivo `_ocorrencias_`)* | inteiro | Número de boletins/ocorrências registrados |
| `Sexo da Vítima` *(apenas no arquivo `_vitimas_`)* | texto | Sexo da vítima |
| `Vítimas` *(apenas no arquivo `_vitimas_`)* | inteiro | Número de vítimas |

### `mvi_feminina_vitimas_uf_proxy.csv`

**Proxy declarado**, não o indicador oficial: filtra `Tipo Crime = Homicídio Doloso` + `Sexo da Vítima = Feminino`.

> ⚠️ Feminicídio é qualificadora própria do homicídio doloso (Art. 121,
> §2º, VI c/c §2º-A do Código Penal - Lei 13.104/2015), condicionada a
> motivo de gênero comprovado (violência doméstica/familiar ou
> menosprezo/discriminação à condição de mulher). **Mulher vítima de
> homicídio doloso não é, por si só, feminicídio.** Este arquivo é uma
> aproximação - use com essa ressalva em qualquer análise, e prefira os
> arquivos `feminicidio_*` assim que estiverem populados.

| Coluna | Tipo | Descrição |
|---|---|---|
| `UF` | texto | Unidade da Federação |
| `Tipo Crime` | texto | Sempre "Homicídio doloso" |
| `Ano` | inteiro | Ano de referência |
| `Mês` | inteiro | Mês de referência |
| `Sexo da Vítima` | texto | Sempre "Feminino" (filtro aplicado) |
| `Vítimas` | inteiro | Número de vítimas |

---

## `datasus_sim/` - SIM/DATASUS

**Fonte:** Sistema de Informações sobre Mortalidade (SIM), Ministério da Saúde/DATASUS.
**Granularidade:** um registro por óbito.

### `feminicidio_serie_historica.csv`

Série consolidada desde 1996 de óbitos **femininos** (`SEXO = 2`) cuja causa básica de morte
(`CAUSABAS`) está classificada nos códigos CID-10 de **agressão (X85–Y09)** ou
**intervenção legal (Y35)** - recorte que permite analisar mortes violentas com
potencial relação a dinâmicas de violência de gênero.

> ⚠️ Assim como o proxy do `mjsp/`, esta base **não é o registro oficial de
> feminicídio**: a Declaração de Óbito não tem campo de "motivo de gênero",
> então o filtro (mulher + causa de agressão) é uma aproximação epidemiológica,
> não a qualificadora penal (Lei 13.104/2015).

| Coluna | Tipo | Descrição |
|---|---|---|
| `DT_NASCIMENTO` | data | Data de nascimento da vítima |
| `DT_OBITO` | data | Data do óbito |
| `DT_CADASTRO_OBITO` | data | Data de cadastro da Declaração de Óbito no SIM |
| `HORA_OBITO` | hora | Hora do óbito |
| `SEXO` | texto | Sempre "FEMININO" (filtro aplicado) |
| `RACA_COR` | texto | Raça/cor: Branca, Preta, Amarela, Parda, Indígena |
| `EST_CIVIL` | texto | Estado civil: Solteira, Casada, Viúva, Divorciada, União Estável |
| `COD_MUNICIPIO_RESID` | código IBGE | Município de residência da vítima |
| `COD_MUNICIPIO_OBITO` | código IBGE | Município de ocorrência do óbito |
| `LOCAL_OCORRENCIA_OBITO` | texto | Hospital, Outros estabelecimentos de saúde, Domicílio, Via pública, Outros, Aldeia indígena |
| `CAUSA_BASICA` | código CID-10 | Código da causa básica do óbito (X85–Y09, Y35) |
| `TIPO_OBITO` | texto | Circunstância: Acidente, Suicídio, Homicídio, Outros |
| `DESCRICAO` | texto | Descrição em português do código CID-10 (ex.: "Homicídio por arma branca") |
| `GESTANTE` | texto | Sim / Não |
| `PUERPERIO` | texto | Sim (até 42 dias após o parto) / Sim (43 dias a 1 ano) / Não |

---

## `ibge/` - PNS/IBGE (Pesquisa Nacional de Saúde)

**Fonte:** IBGE, Pesquisa Nacional de Saúde. Microdados de posição fixa, filtrados para
**mulheres que relataram ter sofrido violência** nos 12 meses anteriores à entrevista.
**Granularidade:** um registro por entrevistada.

> ⚠️ O layout de colunas muda entre as duas edições - 2019 é mais detalhado
> (violência psicológica, física e sexual em blocos de perguntas separados).
> Os microdados brutos (sem filtro/decodificação) estão em `ibge/raw/`.

### `pns_violencia_dom_2013.csv`

| Coluna | Descrição |
|---|---|
| `Unidade da Federação` | UF de residência |
| `Área` | Urbano / Rural |
| `Sexo` | Sempre "Feminino" (filtro aplicado) |
| `Idade` | Idade em anos |
| `Cor ou raça` | Branca, Preta, Amarela, Parda, Indígena, Ignorado |
| `Vítima sofreu violência` | Sempre "Sim" (filtro aplicado) |
| `Tipo de violência` | Física, Sexual, Psicológica, Outro |
| `Meio de violência` | Arma de fogo, objeto pérfuro-cortante, objeto contundente, força corporal, palavras ofensivas, outro |
| `Local da violência` | Residência, Trabalho, Escola/Faculdade, Bar, Via pública, Banco/Caixa eletrônico, Outro |
| `Autor da violência` | Bandido/ladrão/assaltante, Agente legal público, Outro |
| `Vitima buscou ajuda` | Sim / Não |
| `Vitima recebeu atendimento` | Sim / Não |
| `Vitima registrou ocorrência` | Sim / Não |
| `Tipo de serviço de saúde procurado` | UBS, UPA, hospital público/privado, consultório, atendimento domiciliar, outro |
| `Recebeu acompanhamento psicológico` | Sim / Não |
| `Recebeu atendimento social` | Sim / Não |
| `Recebeu acompanhamento legal` | Sim / Não |
| `Frequência da violência` | Uma vez até "quase diariamente" |
| `Tipo de violência sofrida` | Física, Sexual, Psicológica, Outra |
| `Meio utilizado na violência` | Força corporal, arma de fogo, objeto pérfuro-cortante, contundente, veneno, palavras ofensivas, outro |
| `Local da agressão` | Residência, Trabalho, Escola/Faculdade, Bar, Via pública, Outro |
| `Parentesco com agressor` | Cônjuge/ex, pai/mãe, padrasto/madrasta, filho(a), irmão(ã), outro parente, amigo/colega, patrão/chefe, outra pessoa conhecida |
| `Vitima denunciou` | Sim / Não |
| `Agressor foi responsabilizado` | Sim / Não |
| `Recebeu orientação legal` | Sim / Não |
| `Local de atendimento médico` | UBS, UPA, hospital público/privado, consultório, atendimento domiciliar, outro |
| `Recebeu atendimento médico imediato` | Sim / Não |
| `Recebeu atendimento posterior` | Sim / Não |

### `pns_violencia_dom_2019.csv`

Filtro: mulheres que responderam "Sim" a pelo menos uma das 12 situações de violência
listadas abaixo (não depende de uma pergunta única de "sofreu violência", como em 2013).

| Coluna | Descrição |
|---|---|
| `Unidade da Federação` | UF de residência |
| `Área` | Urbano / Rural |
| `Sexo` | Sempre "Feminino" (filtro aplicado) |
| `Idade` | Idade em anos |
| `Cor ou raça` | Branca, Preta, Amarela, Parda, Indígena, Ignorado |
| **Violência psicológica (últimos 12 meses)** | |
| `Ofensa/humilhação em público (12 meses)` | Sim / Não |
| `Gritos/xingamentos (12 meses)` | Sim / Não |
| `Ameaças/redes sociais (12 meses)` | Sim / Não |
| `Ameaça contra pessoa importante (12 meses)` | Sim / Não |
| `Destruiu algo seu (12 meses)` | Sim / Não |
| `Frequência da violência psicológica` | Muitas vezes / Algumas vezes / Uma vez |
| `Autor da violência psicológica` | Cônjuge/ex, namorado/ex, pai/mãe/padrasto/madrasta, filho(a)/enteado(a), irmão(ã), outro parente, amigo/colega/vizinho, empregado(a), patrão/chefe, pessoa desconhecida, policial, outro |
| `Local da violência psicológica` | Residência, Trabalho, Estudo, Bar/restaurante, Via pública, Internet/Redes sociais, Outro |
| **Violência física** | |
| `Agressão física: tapa/bofetada` | Sim / Não |
| `Agressão física: empurrão/segurar/jogar objeto` | Sim / Não |
| `Agressão física: soco/chute/puxão de cabelo` | Sim / Não |
| `Agressão física: estrangular/asfixiar/queimar` | Sim / Não |
| `Agressão física com arma (faca, arma de fogo)` | Sim / Não |
| `Frequência da agressão física` | Muitas vezes / Algumas vezes / Uma vez |
| `Autor da agressão física` | (mesmas categorias do autor psicológico) |
| `Local da agressão física` | Residência, Trabalho, Estudo, Bar/restaurante, Via pública, Outro |
| **Violência sexual** | |
| `Violência sexual (12 meses): toque/beijo/manipulação` | Sim / Não |
| `Violência sexual (12 meses): ameaça/forçar ato sexual` | Sim / Não |
| `Violência sexual na vida: toque/beijo/manipulação` | Sim / Não |
| `Violência sexual na vida: ameaça/forçar ato sexual` | Sim / Não |
| `Frequência da violência sexual` | Muitas vezes / Algumas vezes / Uma vez |
| `Autor da violência sexual` | (mesmas categorias do autor psicológico) |
| `Local da violência sexual` | Residência, Trabalho, Estudo, Bar/restaurante, Via pública, Outro |
| `Deixou de realizar atividades por causa da violência sexual` | Sim / Não |
| `Consequência física por ato sexual forçado` | Sim / Não |
| `Consequência psicológica por ato sexual forçado` | Sim / Não |
| `DST ou gravidez por ato sexual forçado` | Sim / Não |
| **Atendimento** | |
| `Buscou atendimento de saúde` | Sim / Não |
| `Recebeu atendimento de saúde` | Sim / Não |
| `Local do atendimento de saúde` | No local, Farmácia, UBS/PSF, Policlínica, UPA, hospital público/privado, consultório/clínica privada, atendimento domiciliar, outro |
| `Internação por 24h ou mais` | Sim / Não |

---

## `datasen/` - DataSenado (Pesquisa Violência Doméstica e Familiar contra a Mulher)

**Fonte:** Instituto de Pesquisa DataSenado, rodadas bienais (2005–2025, atualmente até 2023 no pipeline).
**Granularidade:** um registro por entrevistada, por rodada.

> ⚠️ Diferente das demais fontes, **as colunas não são fixas entre rodadas**:
> cada edição tem seu próprio questionário e dicionário de dados oficial (a
> pergunta e as opções de resposta mudam de ano para ano). O processamento é
> feito de forma **dinâmica**: o script lê o dicionário oficial de cada rodada
> (`datasen/dict/pnvd_dict_{ano}.xlsx`) e usa-o para (a) trocar o código de
> cada variável pela descrição da pergunta e (b) trocar o código de cada
> resposta pela descrição da categoria. Por isso, para saber as colunas
> exatas de `pnvd_violencia_dom_{ano}.csv`, consulte o dicionário oficial da
> rodada correspondente - o mapeamento de código para nome de coluna
> (`snake_case`, sem acento) segue a descrição da variável no próprio
> dicionário.
>
> Variáveis presentes em praticamente todas as rodadas: UF de residência,
> faixa etária, cor/raça, escolaridade, renda, se já sofreu violência
> doméstica/familiar (em algum momento da vida e nos últimos 12 meses), tipo
> de violência, vínculo com o agressor, se buscou/registrou ajuda e percepção
> sobre a Lei Maria da Penha.

**Bases publicadas por rodada:**

| Arquivo | Conteúdo |
|---|---|
| `datasen/pnvd_violencia_dom_{ano}.csv` | Base **tratada**: colunas e respostas decodificadas pelo dicionário oficial da rodada |
| `datasen/raw/pnvd_{ano}.csv` | Base **bruta**, como distribuída pelo DataSenado (colunas e respostas em código) |
| `datasen/dict/pnvd_dict_{ano}.xlsx` | Dicionário de dados oficial da rodada (fonte de verdade do de-para) |

---

## `macroregiao/` - Macrorregião e Região de Saúde (base auxiliar)

**Fonte:** Ministério da Saúde, Dados Abertos (Macrorregião e Região de Saúde) + planilha de
geolocalização de municípios (`macro_geolocalizacao.xls`).
**Granularidade:** um registro por município.

> Base auxiliar de referência geográfica, usada para cruzar as demais bases
> (via `cod_municipio`/`MUNCOD`, com zero à esquerda padronizado) e permitir
> agregação territorial (por macrorregião de saúde, região de saúde, ou
> coordenadas geográficas).

### `geo_macroregiao.csv`

Resultado do `LEFT JOIN` entre o CSV de macrorregiões (Ministério da Saúde) e a planilha de
geolocalização, pelo código do município. Colunas típicas desse recorte territorial do
Ministério da Saúde (confirme a lista exata direto no arquivo - o join preserva todas as
colunas de ambas as fontes, prefixadas por `m.*` e `g.*`):

| Coluna (origem) | Descrição |
|---|---|
| `cod_municipio` | Código IBGE do município (6 dígitos, com zero à esquerda) |
| `municipio` | Nome do município |
| `cod_uf` / `uf` | Código e sigla da Unidade da Federação |
| `cod_macrorregiao_saude` / `macrorregiao_saude` | Código e nome da macrorregião de saúde |
| `cod_regiao_saude` / `regiao_saude` | Código e nome da região de saúde |
| `MUNCOD` | Código IBGE do município (planilha de geolocalização, usado como chave do join) |
| `latitude` / `longitude` | Coordenadas geográficas do município |

---

*Dúvidas sobre alguma coluna ou precisa de um recorte que não está documentado aqui? Abra uma
Issue seguindo o guia da seção "Sugerindo novas Bases de Dados" do
[README](../README.md).*