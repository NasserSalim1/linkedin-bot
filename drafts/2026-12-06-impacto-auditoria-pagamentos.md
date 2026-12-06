STATUS: teste, NÃO publicar

# Rascunho: auditoria de pagamentos na Unimed Rio Preto, automatizar para priorizar

- **Data:** 2026-12-06
- **Tipo de conteúdo:** IMPACTO
- **Ideia de origem:** pedido direto (case do MVP de auditoria de pagamentos a prestadores, Unimed Rio Preto)
- **Formato:** texto + GIF/MP4 (fluxo animado), com PNG 1080x1350 como alternativa estática
- **Status:** v2, com as respostas do Nasser. Post de teste. Não publicar nem agendar.

## Ângulo (1 linha)

Case técnico com uma posição: automatizar a auditoria não foi tirar o humano do processo, foi decidir onde o tempo dele rende mais. No MVP, Fabric + PySpark + medalhão e ChatGPT nos memorandos reduzem a fila para os poucos casos que importam, priorizados por impacto financeiro.

## Post

Automatizar uma auditoria não significa tirar o humano dela. No MVP de auditoria de pagamentos a prestadores que fiz na Unimed Rio Preto, a decisão principal foi outra: escolher onde o olho humano vale mais.

A conferência podia levar até 6 dias por mês. No MVP, desenhei o fluxo com três saídas: o que está dentro do esperado é aprovado automaticamente, o que foge do padrão vai para revisão humana e a anomalia crítica dispara um alerta.

Por baixo, Microsoft Fabric com PySpark e arquitetura medalhão, separando o dado cru do dado pronto para auditar. Para os memorandos em PDF e Word, usei Power Automate + ChatGPT: nos testes do MVP, a leitura caiu de ~25 min para 3 a 4 min por documento.

Cruzando as anomalias com esses memorandos, a fila mensal no MVP foi de 50 a 70 casos para 3 a 5, priorizados por impacto financeiro: ~93% menos análises manuais. Os casos que sobram são justamente os que merecem a atenção de alguém. É um MVP que o time quer ver em produção.

Muita gente mede automação pelo quanto do processo ficou sem pessoa. Eu prefiro medir pelo quanto do tempo da pessoa foi parar no que tem impacto.

<!-- ~1.150 caracteres, 0 emojis -->

## Sugestão de visual

- **Formato aprovado:** Arquitetura / fluxo (skill identidade-visual), desenhado como um funil de cima para baixo. GIF/MP4 de 5 a 6 s; PNG estático do estado final como alternativa.
- **Etiqueta:** `CASO REAL` (contorno tinta, sem fundo amarelo).
- **Título (até 8 palavras):** "De 50–70 casos para 3–5", com marca-texto amarelo só em "3–5".
- **Subtítulo (apoio `#64676D`):** "Resultado do MVP · auditoria de pagamentos no Microsoft Fabric". Deixa claro que os números são do MVP, não de produção.
- **Conteúdo, de cima para baixo:**
  1. Caixa larga (concreto `#D6DBDB`): `50–70 casos/mês`.
  2. Caixa do meio (branca, contorno 3 px, sombra sólida 6 px): `cruzamento com memorandos`, com `PySpark · medalhão` em JetBrains Mono, cor de apoio.
  3. Três saídas lado a lado: `aprovação automática` (branca), `revisão humana` (branca), `alerta crítico` (branca, com um pequeno sinal de alerta em tinta; sem vermelho, que é só para erro/diff).
  4. A saída "revisão humana" desemboca na caixa final, estreita, **em amarelo `#FFE14D`**: `3–5 priorizados por impacto`. É o único ponto amarelo da arte além do marca-texto do título.
- **Animação:** várias bolinhas ciano (`#25B5E8`) entram pela caixa larga e descem até o cruzamento. Ali a maioria segue para "aprovação automática", algumas poucas descem para "revisão humana" e chegam à caixa amarela. **Momento de impacto:** quando a última bolinha chega, bate um carimbo em tinta sobre a caixa amarela com `~93% menos análises manuais`, e o estado final fica parado por 2 s ou mais. Título, etiqueta e subtítulo visíveis desde o primeiro quadro; sem giros nem quiques.
- **Ponto a destacar:** a caixa final "3–5 priorizados por impacto": poucos casos, revisados por uma pessoa.
- **Cor e logo da ferramenta (PENDÊNCIA):** a cor e o logo do Microsoft Fabric ainda não estão definidos na skill. Até lá, usar a paleta base com ciano e **sem logo** no topo direito. Não chutar a cor nem baixar logo sem o Nasser confirmar e incluir na skill e em `assets/logos/`.
- **Rodapé:** linha de contorno, nome do Nasser à esquerda e `in/nassersalim` à direita, sem círculo de foto (ainda não existe `assets/foto.jpg`).
- **Dados:** só os números confirmados no CLAUDE.md (50–70, 3–5, ~93%), apresentados como resultado do MVP. Sem os "6 dias" na arte. Cerca de 30 palavras. Nada copiado das referências da raiz do projeto.

## Perguntas em aberto

1. **Raciocínio:** priorizar em vez de automatizar tudo foi uma decisão consciente sua desde o desenho? O post afirma isso como "a decisão principal". Se não foi bem assim, eu ajusto. Se foi, posso contar em uma frase como você chegou nela (só com o que você me disser).
2. **Memorandos:** o post não explica o que são. Dá para descrever de forma genérica (sem dado de paciente nem de prestador) ou é melhor manter vago?
3. **"Nos testes do MVP":** escrevi assim no tempo de leitura dos memorandos para não sugerir uso em produção. Confere com como você mediu os ~25 min → 3–4 min?
4. **Fabric:** cor oficial e logo para incluir na skill identidade-visual (pendência acima).

## Checklist

- [x] Gancho funciona nas 2 primeiras linhas ("Automatizar uma auditoria não significa tirar o humano dela.")
- [x] Um ponto concreto: decisão de desenho (três saídas + priorização por impacto financeiro), com ferramentas reais (Fabric, PySpark, medalhão, Power Automate + ChatGPT)
- [x] Tom do CLAUDE.md: seguro, direto, nem manual nem guru
- [x] 0 emojis; ~1.150 caracteres (limite ~1.300)
- [x] Sem clichês listados ("jornada", "transformador", "no mundo de hoje", "Concorda? 👇") e sem frases de uma linha empilhadas
- [x] Serve ao objetivo (emprego) e ao público (tech lead/recrutador): mostra decisão técnica, raciocínio e resultado
- [x] Sugestão de visual incluída (formato aprovado, o que mostra, ponto a destacar, pendência do Fabric)
- [x] Cumpre o objetivo do tipo IMPACTO: case real com decisão, como fez e ganho
- [x] Tem algo só dele (o case e a decisão) e uma posição discutível (medir automação pelo tempo humano bem usado, não pelo humano removido)
- [x] Status do MVP honesto: todos os números aparecem como resultado do MVP ("no MVP", "nos testes do MVP"); nada diz que está em produção nem que os 6 dias por mês foram liberados; "um MVP que o time quer ver em produção" é verdadeiro e positivo; não cita burocracia, TI nem o motivo de não ter subido
- [x] Trabalho atual: não se aplica (Unimed Rio Preto é empresa anterior, citada de forma positiva). Mesmo assim, conferido:
  - [x] Nada de "antes era ruim": não diz "100% manual" nem critica o processo; só cita o tempo, que é dado confirmado
  - [x] Nenhum dado sensível: nada de paciente, dado de saúde, prestador, valor financeiro ou sistema interno
  - [x] Crédito justo: o Nasser fez o MVP sozinho (confirmado), então "fiz" e "desenhei" estão corretos; o post não menciona nem compara outras pessoas do time
  - [x] A empresa leria tranquila: o texto fala do ganho e termina com o time querendo o MVP em produção
- [x] Nenhum tema proibido, nada confidencial
- [x] Nenhum fato inventado: só os números do CLAUDE.md (6 dias, ~25 → 3–4 min, 50–70 → 3–5, ~93%), sem arredondar, e as respostas do Nasser (autoria, ChatGPT, status do MVP); o resto virou pergunta
