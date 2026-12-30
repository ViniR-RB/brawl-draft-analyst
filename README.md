# Brawl Draft Analyst API

API de análise e recomendação de drafts competitivos de Brawl Stars, inicialmente sem app mobile.

## Objetivo

Dado um draft 3v3 completo, estimar a chance de vitória de cada brawler elegível para o próximo pick usando dados exclusivamente profissionais, dataset versionado e machine learning.

Contexto considerado:

- modo e mapa;
- patch e data;
- bans;
- ordem e posição dos picks;
- composição aliada;
- composição adversária;
- resultado da partida.

## Escopo atual

- API REST;
- dataset versionado;
- pipeline de ingestão manual e automatizada;
- treinamento, avaliação e versionamento de modelos;
- endpoint de recomendação;
- histórico de buffs e nerfs como feature temporal;
- somente drafts completos no dataset principal;
- dados profissionais.

O app mobile e a camada de sobreposição ficam fora deste ciclo.

## Contrato inicial da API

### `POST /v1/recommendations`

Entrada:

```json
{
  "mode": "knockout",
  "map": "Canal Grande",
  "patch": "x.y.z",
  "bans": ["BrawlerA", "BrawlerB"],
  "ally_picks": ["BrawlerC", "BrawlerD"],
  "enemy_picks": ["BrawlerE", "BrawlerF"],
  "position": "last"
}
```

Saída esperada:

```json
{
  "model_version": "...",
  "recommendations": [
    {
      "brawler": "BrawlerG",
      "win_probability": 0.64,
      "confidence": "medium",
      "sample_size": 128
    }
  ]
}
```

O modelo deve rejeitar ou sinalizar contextos fora da cobertura do dataset, em vez de produzir falsa precisão.

## Dataset

Uma partida só entra no conjunto principal quando contém draft completo, resultado, mapa, modo, patch e fonte. Cada registro deve manter sua evidência de origem.

Campos mínimos:

- `match_id`, `tournament`, `date`, `source`;
- `patch`, `mode`, `map`;
- bans por time;
- picks ordenados com time e posição;
- vencedor.

## Balanceamento

Buffs e nerfs são registrados por brawler, atributo, valor anterior, valor novo, patch, data, fonte oficial e snapshot/link da nota. O pipeline usa a vigência do patch para evitar vazamento temporal e mistura indevida de metas.

## Machine learning

A primeira implementação deve começar com um baseline interpretável e validação temporal, por exemplo regressão logística ou gradient boosting, comparando-se contra uma heurística simples. Métricas principais:

- log loss;
- Brier score;
- calibração das probabilidades;
- acurácia/top-k da recomendação;
- desempenho por mapa, modo, posição e patch.

A divisão de treino e teste deve respeitar o tempo: patches antigos treinam e patches posteriores validam. Nenhum resultado futuro pode entrar nas features de uma partida passada.

## Fora deste ciclo

- app mobile;
- overlay sobre o jogo;
- dados pessoais do jogador;
- recomendações com drafts incompletos;
- mistura indiscriminada de patches;
- otimização por popularidade sem relação com vitória.

DATA_SOURCES.md

## Dataset normalizado

O schema canônico está em `data/schema.sql`. O pipeline separa `matches`, `draft_actions` e `balance_changes`, preservando VOD, timestamp, fonte, confiança da anotação e vigência de buffs/nerfs. `app/dataset.py` rejeita drafts incompletos antes do treinamento.

python -m app.seed

## Pre-commit

Instale os hooks com:

```bash
pip install -r requirements-dev.txt
pre-commit install
pre-commit run --all-files
```

## Draft 2-2-1-1

`POST /v1/recommendations` calcula o próximo turno automaticamente. O request recebe `map`, `first_pick_team` (`my_team` ou `enemy`), `my_team_picks`, `enemy_picks` e `bans`. A ordem é dois picks do primeiro time, dois do segundo, depois um last pick de cada time.

## Finalização do fluxo

A ordem do draft é testada para os dois lados que começam. O serviço de importação valida CSV/JSON antes da persistência. O ciclo seguinte deve alimentar o banco com drafts profissionais reais e treinar o modelo temporal.
