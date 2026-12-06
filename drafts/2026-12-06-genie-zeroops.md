STATUS: rascunho, NÃO publicar

# Rascunho: Genie ZeroOps, a IA que acha a causa raiz (e por que o humano continua no loop)

- **Data:** 2026-12-06
- **Ideia de origem:** ideas/2026-12-06-ideias.md, ideia 2 (usando só a seção "Ideia 2: fatos verificados")
- **Formato:** texto + imagem (PNG 1080x1350) ou GIF curto
- **Status:** v1, aguardando revisão do Nasser. Não publicar nem agendar.

## Ângulo (1 linha)

Novidade da Databricks com opinião madura: o Genie ZeroOps acelera muito o debug, mas a correção passa por revisão humana. A IA é copiloto, não piloto, e a própria documentação dá os motivos.

## Post

Quem já abriu log de job quebrado de manhã cedo sabe que o mais demorado costuma ser achar a causa, não escrever a correção. A Databricks lançou uma IA que mira exatamente nessa parte.

O Genie ZeroOps é um agente que roda em segundo plano, sem prompt: monitora jobs, pipelines e tabelas, detecta falhas e tabelas desatualizadas ou incompletas, aponta a causa raiz (mudança de código, de schema, falha upstream) e propõe a correção. Está em Beta desde 12/11/2026.

Vejo muito valor nisso, e o desenho ajuda: ele não muda dados nem código de produção sem a sua aprovação. Em job com código no Git, o push só acontece se você pedir e confirmar.

Mas dois pontos da própria documentação mostram por que o humano continua no loop. Se você indicar a branch padrão como destino, o commit vai direto para ela e pula a revisão de PR. E ele não detecta perda de performance nem aumento de custo: um job pode ficar mais lento e mais caro sem que ele aponte nada.

Para mim, aqui a IA é copiloto, não piloto. Ela encurta o caminho até a causa raiz, mas quem aprova precisa entender o pipeline para saber se a correção faz sentido. Branch protegida e PR revisado continuam valendo.

Fonte oficial: https://docs.databricks.com/aws/en/zeroops/

<!-- Link escolhido pelo Nasser: no próprio texto. Release notes de novembro/2026, se precisar: https://docs.databricks.com/en/release-notes/product/2026/november -->

## Sugestão de visual

- **Formato aprovado:** Arquitetura / fluxo, da skill identidade-visual. A arte DESENHA o ciclo, não compara caixas. Funciona como PNG estático, mas o ideal é GIF/MP4 de 5 a 6 s.
- **Etiqueta:** `ARQUITETURA` (contorno tinta, sem fundo amarelo, para o amarelo ficar reservado ao ponto principal).
- **Título (7 palavras):** "A IA propõe. Quem aprova é você.", com marca-texto amarelo só em "aprova".
- **Subtítulo (apoio `#64676D`):** "Genie ZeroOps · Beta desde 12/11/2026".
- **Conteúdo: o fluxo, de cima para baixo**, 6 caixas brancas com contorno de 3 px e sombra sólida de 6 px, ligadas por setas tinta:
  1. `job falha`, com um pequeno X vermelho (`#D64545`, uso permitido para erro), texto em JetBrains Mono.
  2. `detecta`
  3. `causa raiz`
  4. `propõe correção`
  5. **`você aprova`**: a caixa principal, maior que as outras, com fundo amarelo `#FFE14D`, texto tinta e um ícone simples de pessoa. Desenhada como um portão/cancela no meio do fluxo: a seta que chega nela termina numa barra, mostrando que nada passa sem esse ok.
  6. `correção aplicada`, com um pequeno check verde (`#1E8A5A`, uso permitido para acerto).
- **Fronteira máquina x humano:** as etapas 2, 3 e 4 ficam dentro de um contorno tracejado com o rótulo `Genie ZeroOps` em mono (cor de apoio). A caixa "você aprova" fica FORA desse contorno, deixando visível que a decisão não é da IA. Nada mais em ciano além das bolinhas da animação.
- **Animação:** uma bolinha ciano (`#25B5E8`) sai de "job falha" e percorre detecta → causa raiz → propõe correção. Ao chegar em "você aprova", ela para na cancela por cerca de 1 s; a cancela abre e a bolinha segue até "correção aplicada", onde o check aparece. Estado final parado por 2 s ou mais. Título, etiqueta e subtítulo visíveis desde o primeiro quadro; sem giros nem quiques.
- **Ponto a destacar:** a etapa "você aprova", o portão humano entre a proposta da IA e a produção.
- **Rodapé:** linha de contorno, nome do Nasser à esquerda e `in/nassersalim` à direita, sem círculo de foto (ainda não existe `assets/foto.jpg`).
- Cerca de 25 palavras na arte. Nenhum número além da data de lançamento, que está na fonte. Nada copiado das referências da raiz do projeto.

## Perguntas em aberto

- O post não diz que o Nasser testou o ZeroOps. Se ele já tiver testado, dá para trocar "Vejo muito valor nisso" por algo em primeira pessoa, mas só com o que ele de fato viu.
- Link no primeiro comentário ou no próprio texto? O rascunho está com "link no primeiro comentário".
