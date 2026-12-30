# Briefing atualizado

## Decisão

O primeiro ciclo será somente **API + dataset + machine learning**. O app mobile foi adiado até que o modelo e o contrato da API sejam validados.

## Produto atual

Uma API recebe o estado completo de um draft profissional e retorna os brawlers elegíveis ordenados por probabilidade estimada de vitória. A API deve incluir versão do modelo, amostra, confiança e alertas de cobertura.

## Dados

O dataset principal exige drafts completos, incluindo bans, ordem de picks, mapa, modo, patch, resultado e fonte. A ingestão poderá ser manual ou automatizada, mas toda linha precisa manter evidência de origem.

## Balanceamento

Notas oficiais da Supercell são a fonte primária para buffs e nerfs. As mudanças são normalizadas em uma tabela versionada e entram como informação temporal, respeitando a vigência do patch.

## ML

O desenvolvimento começa com baseline interpretável, validação temporal e comparação contra heurística. O objetivo é estimar chance de vitória, não apenas prever o vencedor ou reproduzir popularidade.
