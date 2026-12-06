---
name: identidade-visual
description: Identidade visual dos posts do Nasser no LinkedIn (paleta amarelo + ciano, fontes, assinatura, formatos aprovados e regras de animação). Use sempre que for criar, revisar ou ajustar uma imagem, GIF, gráfico, infográfico, carrossel ou qualquer visual de post, ou quando pedirem "faz o visual", "cria a arte", "gera o card", "monta o gráfico" ou "segue a identidade".
---

# Identidade visual

Estilo: **claro, minimalista e com personalidade**. Fundo claro, contornos escuros marcados, marca-texto amarelo no título e caixas com sombra sólida (sem desfoque). Cada arte comunica **uma ideia só**.

Os tokens prontos para usar em HTML/CSS estão em [tokens.css](tokens.css).

## Paleta e papéis de cada cor

| Papel | Cor | Uso |
|---|---|---|
| Fundo | `#F5F6F3` | fundo da arte (nunca branco puro) |
| Tinta | `#26282E` | texto, contornos, eixos, sombras sólidas (nunca preto puro) |
| Apoio | `#64676D` | subtítulos, legendas, rótulos de eixo |
| Linha | `#E0E3E1` | grades de gráfico e divisórias leves |
| **Amarelo** (destaque) | `#FFE14D` | o que importa: marca-texto no título, o resultado, o "depois", a camada final |
| **Ciano** (secundária) | `#25B5E8` | segunda série dos gráficos, a resposta certa, os marcadores |
| Concreto (neutro) | `#D6DBDB` | o "antes", o que serve de comparação, o que é neutro |
| Caixa | `#FFFFFF` | interior das caixas com contorno |

Regras:
- O amarelo marca **um** ponto por arte: o título e o dado principal. Se tudo é amarelo, nada se destaca.
- Texto em cima de amarelo ou ciano é sempre na cor tinta, nunca branco (branco no ciano fica ilegível).
- Gráficos usam, nesta ordem: amarelo (principal), ciano (secundária), tinta e concreto. No máximo 4 cores por gráfico.
- Vermelho (`#D64545`) e verde (`#1E8A5A`) só aparecem em diffs de código e em erro/acerto, nunca como decoração.

## Cor e logo da ferramenta

Quando o post é sobre uma ferramenta específica, a arte mostra a ferramenta e o autor ao mesmo tempo:

- **A cor da ferramenta substitui o ciano** em tudo que é dele: linhas e setas do fluxo, a bolinha animada, as barras e séries secundárias e os marcadores. Fundo, tinta, fontes, layout e rodapé não mudam.
- **O amarelo nunca muda.** Ele é a assinatura do Nasser e continua sendo o único marca-texto do título.
- **O logo oficial da ferramenta** fica ao lado da etiqueta, no topo direito, com altura parecida com a da etiqueta (de ~40 a 56 px na arte de 1080 px). Ele nunca pode ser maior que o título nem virar o elemento principal, para o post não parecer conteúdo oficial da empresa. Use o logo sem distorcer e sem recolorir.
- Os logos ficam em `assets/logos/<ferramenta>.svg` (ou `.png`), tirados do kit de imprensa ou do guia de marca oficial. **Se o logo não estiver lá, pergunte ao Nasser** antes de baixar qualquer coisa. Nunca desenhe o logo à mão nem use uma imitação.
- **Uma ferramenta por arte.** Em comparações (X vs Y), cada lado usa a cor e o logo da sua ferramenta.
- Se o assunto for um conceito geral, sem ferramenta, a arte usa a paleta base com ciano.

| Ferramenta | Cor | Observação |
|---|---|---|
| Databricks | `#FF3621` | vermelho-laranja; texto em cima dele sempre na cor tinta |
| Apache Airflow | `#017CEE` | azul |
| Snowflake | `#29B5E8` | quase igual ao nosso ciano |
| Outras (dbt, Fabric, Power BI...) | a definir | confira no guia de marca oficial antes do primeiro uso e peça ao Nasser para incluir aqui; nunca chute |

## Tipografia

- **Títulos:** Space Grotesk, peso médio, de 44 a 64 px numa arte de 1080 px de largura.
- **Texto:** Inter, de 26 a 32 px.
- **Etiquetas, código e terminal:** JetBrains Mono.
- No celular, nenhum texto pode ficar menor que 22 px na arte de 1080 px.

## Anatomia de toda arte

1. **Etiqueta** no topo: texto mono em CAIXA ALTA, com contorno (ex.: `CASO REAL`, `NOVIDADE`, `ARQUITETURA`). O selo `NOVIDADE` tem fundo amarelo. Se o post for sobre uma ferramenta, o logo dela fica no topo direito (veja "Cor e logo da ferramenta").
2. **Título** de até 8 palavras, com **uma** palavra ou número no marca-texto amarelo.
3. **Subtítulo** opcional, de uma linha, na cor de apoio.
4. **Conteúdo visual:** um gráfico, até 3 itens, um fluxo ou uma comparação.
5. **Rodapé:** linha de contorno; à esquerda, a foto redonda do Nasser (com contorno tinta) e o nome; à direita, o @ do LinkedIn. Enquanto não existir `assets/foto.jpg`, o rodapé leva só o nome e o @, sem círculo vazio no lugar da foto.

Margem interna mínima de 64 px. Contornos de 3 px e sombra sólida deslocada de 6 px na cor tinta (na arte de 1080 px).

## Densidade

- Uma ideia por arte, com **no máximo ~30 palavras**. O detalhe vai no texto do post.
- Listas com no máximo 3 itens, e checklists com no máximo 5.
- O carrossel é a exceção: uma ideia por slide, de 5 a 10 slides.

## Formatos aprovados

| Formato | Quando usar | Animação |
|---|---|---|
| Gráfico de barras | antes × depois, comparar etapas | barras crescendo em sequência e valores aparecendo |
| Gráfico de rosca | distribuição de um todo (custo, tempo) | fatias preenchendo uma por vez |
| Gráfico de linha | tendência ao longo do tempo | linha se desenhando e o ponto final em amarelo |
| Notícia / lista | novidade de ferramenta, até 3 pontos | selo pulsando e itens entrando um por um |
| Arquitetura / fluxo | pipeline, camadas, integração | dados (bolinhas) correndo entre as caixas |
| Comparação | X vs Y lado a lado | lado vencedor ou recomendado em ciano |
| Mito × verdade | derrubar uma crença comum | mito riscado e verdade entrando |
| Linha do tempo | trajetória ou evolução de uma ferramenta | marcos acendendo em sequência |
| Código antes × depois | melhoria de SQL ou Python em formato diff | linhas trocando |
| Checklist | boas práticas | itens sendo marcados um por um |
| Terminal / log | erro real e a lição | texto sendo digitado e cursor piscando |
| Carrossel (PDF) | guias e passo a passo | estático, 1080×1350 por slide |
| Tirinha / conversa | humor da bolha dev: uma situação que todo mundo já viveu, com escalada até o absurdo (posts de engajamento) | quadros ou balões de chat entrando um por um; o último é a piada |

**Tirinha / conversa:** de 3 a 4 quadros ou balões, sempre na paleta e nas fontes da identidade. Os personagens são simples e próprios, como avatares geométricos, ícones ou uma conversa estilo chat (Slack, Discord, WhatsApp genérico). A graça vem da escalada: cada resposta é mais exagerada que a anterior, e a última é o soco. Nunca use nem copie quadrinhos, personagens ou desenhos de outros artistas.

**Não usar:** número gigante isolado e "expectativa × realidade" no formato de duas caixas (formatos avaliados e recusados).

## Tamanho e animação

- Imagem: PNG de **1080×1350** (retrato 4:5).
- Animação: GIF ou MP4, com ciclo de 4 a 6 s e o **estado final parado por pelo menos 2 s**, para dar tempo de ler.
- O primeiro quadro já precisa ser legível: título e etiqueta aparecem desde o início, e só o conteúdo anima.
- Animação serve para mostrar o dado. Nada de giros, quiques ou efeitos decorativos.
- Toda animação termina num **momento de impacto** no ponto principal: um carimbo que bate, um número que fecha, um destaque que acende. Só "a coisa chegou no fim" não basta.

## Dados

- Gráficos só com números **reais**, vindos do Nasser ou de uma fonte pública citada. Nunca invente números para "ficar bonito". Se faltar o dado, pergunte.

## Conferência final

- [ ] Fundo `#F5F6F3`, tinta `#26282E`, sem branco puro de fundo e sem preto puro
- [ ] Amarelo em um único ponto de destaque
- [ ] Post sobre ferramenta: a cor dela no lugar do ciano e o logo oficial no topo direito, menor que o título
- [ ] Nenhum texto branco sobre amarelo ou ciano
- [ ] Etiqueta, título com marca-texto e rodapé com nome e @ (e foto, se `assets/foto.jpg` existir)
- [ ] Formato da lista de aprovados
- [ ] No máximo ~30 palavras (exceto carrossel)
- [ ] 1080×1350, legível no celular
- [ ] Animação com estado final parado por 2 s ou mais
- [ ] Dados reais e com fonte
