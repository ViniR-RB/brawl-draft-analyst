# Roadmap de implementação

A PR acompanha a evolução do protótipo até uma API de ML alimentada por drafts profissionais reais.

## Fases

### 1. Dataset profissional

- [ ] Criar portal de descoberta de torneios, séries e partidas.
- [ ] Indexar mundiais e campeonatos oficiais por ano, torneio e fase.
- [ ] Registrar URL de VOD, timestamp, times, modo, mapa e patch.
- [ ] Coletar inicialmente 20 a 50 drafts completos.
- [ ] Fazer dupla anotação e reconciliação com `annotation_confidence`.
- [ ] Preservar evidência e fonte em cada registro.

### 2. Importação e qualidade

- [ ] Implementar importador CSV/JSON de anotações.
- [ ] Normalizar nomes de brawlers, mapas, modos e patches.
- [ ] Rejeitar drafts incompletos, duplicados ou inconsistentes.
- [ ] Validar ambos os times, seis picks, bans, posições e vencedor.
- [ ] Adicionar testes de aceitação para registros válidos e inválidos.

### 3. Portal de fontes

O portal será uma camada de catalogação, não um reprodutor ou downloader no MVP. Ele deve permitir:

- pesquisar torneio, ano, fase, time e jogador;
- listar séries e partidas disponíveis;
- abrir a fonte original do VOD;
- marcar uma partida como pendente, em anotação, revisada ou rejeitada;
- iniciar a anotação do draft;
- salvar timestamp e confiança;
- evitar duplicação por URL, torneio, série e partida.

A arquitetura deve usar adaptadores de fonte, pois cada torneio pode expor metadados em formatos diferentes. Só armazenaremos links e metadados permitidos pela fonte, respeitando termos de uso e direitos autorais.

### 4. API e dataset canônico

- [ ] Trocar o CSV fixture por `matches`, `draft_actions` e `balance_changes`.
- [ ] Criar endpoint para importar e validar drafts.
- [ ] Criar endpoint de consulta de torneios e partidas.
- [ ] Criar health check de cobertura do dataset.
- [ ] Manter o fixture em memória para E2E.

### 5. Buffs e nerfs

- [ ] Importar notas oficiais da Supercell.
- [ ] Normalizar atributo, valor anterior, valor novo, patch e data.
- [ ] Associar a mudança ao período de vigência.
- [ ] Impedir vazamento temporal no treinamento.
- [ ] Testar partidas antes e depois de cada mudança.

### 6. Machine learning

- [ ] Gerar features de mapa, modo, patch, bans, picks, posição, sinergia e matchup.
- [ ] Criar target de vitória.
- [ ] Usar divisão temporal entre treino e teste.
- [ ] Comparar regressão logística/gradient boosting ao baseline.
- [ ] Medir log loss, Brier score, calibração, top-1 e top-3.
- [ ] Versionar modelo e dataset.
- [ ] Servir o modelo pela API.

### 7. Operação

- [ ] Executar testes locais e E2E em memória.
- [ ] Validar Docker Compose.
- [ ] Criar CI para testes e validação de tipos.
- [ ] Documentar execução, ingestão e treinamento.
- [ ] Revisar cobertura e fazer merge somente após os checks.

## Critério de pronto do primeiro ciclo

O primeiro ciclo estará pronto quando um draft profissional catalogado no portal puder ser importado, validado, transformado em features e consultado pela API com recomendação versionada e métricas reproduzíveis.

## Portal Maestri e execução atual

O Maestri pode ser usado para navegação assistida quando houver necessidade de acessar Liquipedia, YouTube, páginas oficiais ou start.gg. O portal não substitui a validação das anotações no VOD.

Próximo incremento de implementação:

1. portal mínimo de catálogo;
2. importador CSV/JSON;
3. dataset profissional piloto;
4. balance changes;
5. features e baseline real;
6. primeiro modelo ML;
7. endpoint de recomendação com modelo;
8. CI e validação Docker.

## Checklist de fechamento do primeiro ciclo

- [ ] Persistir catálogo em SQLite.
- [ ] Importar CSV/JSON de drafts anotados.
- [ ] Gerar features canônicas do draft.
- [ ] Coletar e revisar 20-50 drafts profissionais reais.
- [ ] Importar buffs/nerfs oficiais.
- [ ] Treinar e avaliar modelo temporal.
- [ ] Servir modelo versionado na API.
- [ ] Executar CI, Docker e health checks.

## Fila inicial de VODs

A fila inicial está em `data/source_matches_seed.csv`. Os registros foram adicionados como `pending`, sem inventar times ou drafts. A anotação só deve avançar após conferência visual do VOD.

## Estado após validação de referências

Concluído nesta PR:

- [x] API de recomendação com draft 2-2-1-1.
- [x] Catálogo de fontes persistente em SQLite.
- [x] Importação de fila de VODs.
- [x] Endpoint de anotação completa.
- [x] Persistência de `matches` e `draft_actions`.
- [x] Validação contra brawlers, mapas e modos seedados.
- [x] Testes E2E, CI e pre-commit.

Próximas etapas, nesta ordem:

- [ ] Importar e versionar buffs/nerfs oficiais.
- [ ] Preencher e revisar drafts profissionais reais.
- [ ] Gerar features canônicas do draft.
- [ ] Treinar e avaliar o modelo com split temporal.
- [ ] Servir o modelo versionado na recomendação.
- [ ] Validar Docker, health checks e documentação operacional.
- [ ] Revisar a PR e fazer merge após os checks.

O fixture continua sendo apenas fallback de desenvolvimento. O modelo não deve ser considerado validado enquanto não houver corpus profissional revisado.
