# Estratégia de fontes e coleta

## Fonte inicial

O corpus inicial será construído a partir de VODs oficiais de torneios profissionais. A API oficial da Supercell e battle logs podem complementar metadados, mas não são considerados suficientes para bans e ordem completa do draft.

## Protocolo de anotação

1. Selecionar uma amostra de VODs oficiais.
2. Fazer duas anotações independentes por partida.
3. Registrar bans, picks, ordem, mapa, modo, patch, resultado, timestamp e URL.
4. Conferir cada registro contra o timestamp do VOD.
5. Resolver divergências por reconciliação e registrar `confidence`.
6. Medir concordância antes de ampliar o corpus.

## Requisitos de publicação

Cada linha do dataset precisa preservar a evidência de origem. Não misturar partidas sem patch conhecido no conjunto principal. A coleta automatizada deve ser um adaptador substituível, pois a cobertura de drafts completos em APIs públicas é incerta.

## Próximo passo

Coletar manualmente uma amostra piloto e validar o schema antes de treinar o primeiro modelo real.

## Portal de descoberta

A combinação inicial recomendada é Liquipedia para índice de torneios e séries, YouTube oficial para VODs e páginas oficiais para confirmação. `start.gg` pode complementar brackets quando o evento estiver hospedado lá, via Developer Portal, mas requer autenticação e depende do organizador. PandaScore, Toornament e Battlefy ficam como integrações futuras até confirmar cobertura de Brawl Stars.

A API oficial da Supercell não é tratada como fonte de esports, brackets ou VODs. Ela pode complementar dados do jogo, mas não substitui a anotação do draft.

## Uso do Maestri

Quando a fonte exigir navegação web, o Maestri pode localizar torneios, abrir VODs e registrar URLs/timestamps no catálogo. A anotação final deve continuar sendo validada contra o vídeo e não deve depender apenas de texto automatizado.
