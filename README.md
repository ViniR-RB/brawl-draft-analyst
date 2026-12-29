# Brawl Draft Analyst

Briefing do MVP de um app mobile para recomendar picks em drafts competitivos de Brawl Stars.

## Objetivo

Durante um draft 3v3, recomendar o brawler com maior probabilidade estimada de vitória usando exclusivamente dados profissionais e o contexto completo da partida:

- modo e mapa;
- patch e data;
- bans;
- ordem de picks (first, mid e last pick);
- composição aliada;
- composição adversária;
- resultado da partida.

O app deve retornar a recomendação mais forte, com evidências suficientes para explicar o score e sua confiança.

## Escopo do MVP completo

### Entrada de dados

O sistema aceitará duas formas de ingestão:

1. **Manual**: formulário/importação para cadastrar drafts completos a partir de VODs, screenshots ou planilhas.
2. **Automatizada**: adaptador para fontes públicas/API, sem acoplar o domínio a uma única fonte.

Uma partida só entra no conjunto principal quando contém o draft completo. Registros incompletos ficam separados e não alimentam a recomendação do MVP.

### Dados mínimos por partida

- identificador, torneio, série/mapa da série e data;
- patch/versionamento do jogo;
- modo e mapa;
- bans de cada time;
- ordem e posição de cada pick;
- lado/time vencedor;
- fonte e evidência do registro.

### Balanceamento

O histórico de buffs e nerfs será uma dimensão obrigatória do modelo. Cada mudança deve registrar:

- brawler;
- atributo alterado;
- valor anterior e novo valor;
- patch e data de vigência;
- fonte oficial;
- link ou snapshot da nota de atualização.

As recomendações priorizarão o patch atual e dados compatíveis. O histórico será usado para análise de impacto em janelas antes/depois, sem assumir que buff sempre significa aumento de força competitiva.

### Recomendação

A saída prioriza **maior chance de vitória**, não popularidade. O resultado deve incluir:

- brawler recomendado;
- probabilidade/score estimado;
- tamanho da amostra;
- nível de confiança;
- contribuição de mapa, composição aliada, counters e posição no draft;
- alerta quando houver pouca evidência ou mudança recente de balanceamento.

## Decisões de produto

- Plataforma inicial: app mobile que roda sobre o fluxo do jogo.
- Público inicial: jogadores que usam drafts profissionais como referência.
- Dados de treino: exclusivamente partidas profissionais.
- MVP: somente drafts completos.
- Recomendação: foco em chance de vitória.
- Ingestão: manual e automatizada.
- Balanceamento: notas oficiais como fonte primária, com snapshot próprio versionado.

## Perguntas ainda abertas

- fonte/licença e cobertura dos drafts profissionais;
- mecanismo de captura no mobile e limites de sobreposição;
- definição operacional de patch atual;
- modelo estatístico e limiar mínimo de amostra;
- stack mobile e backend.

## Critério de sucesso

Dado um draft completo de um mapa e patch suportados, o app retorna uma recomendação reproduzível, baseada em dados profissionais versionados, e evita recomendar com falsa precisão quando a amostra é insuficiente.
