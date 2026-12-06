STATUS: teste, NÃO publicar

# Rascunho: o conselho que escala sozinho (do "aprende SQL" ao data mesh em Kubernetes)

- **Data:** 2026-12-06
- **Tipo de conteúdo:** ENGAJAMENTO (humor da bolha de dados + posição discutível)
- **Ideia de origem:** pedido direto do Nasser, inspirado num post de outro criador (tirinha sobre iniciantes). Usado só como inspiração de mecânica (escalada até o absurdo); texto, estrutura, personagens e imagem são próprios e da bolha de dados.
- **Formato:** texto + GIF/MP4 no formato "Tirinha / conversa" (PNG 1080x1350 do estado final como alternativa estática)
- **Status:** v1, post de teste. Não publicar nem agendar.

## Ângulo (1 linha)

Humor com posição: a thread de conselhos para o júnior escala de "aprende SQL" até "data mesh em Kubernetes", e a provocação é que o primeiro conselho era o único certo; o Nasser, que aprendeu muito sozinho, defende conselho no tamanho certo.

## Post

Um júnior pergunta "como eu começo em engenharia de dados?" e, quatro respostas depois, já recebeu a missão de subir um data mesh em Kubernetes.

A primeira resposta é "aprende SQL". Ótimo conselho. A segunda: "SQL é básico, vai direto de Spark". A terceira avisa que batch é coisa do passado e que o certo é streaming com Kafka e Flink. A quarta já subiria o data mesh. Ninguém ali está mentindo, essas ferramentas resolvem problema de verdade. Só que nenhum desses problemas é o de quem está começando.

Minha posição: o primeiro conselho era o único certo. SQL bem escrito e um pipeline batch que roda todo dia sem quebrar ensinam modelagem, carga incremental, idempotência e o que fazer quando o job falha às 6h. Spark e streaming ficam bem mais fáceis depois, porque aí você sabe qual dor eles resolvem.

Aprendi boa parte do que sei sozinho, sem um sênior por perto, e por isso sei o peso de um conselho no tamanho certo. Para quem está começando, cada ferramenta "obrigatória" a mais vira um motivo para achar que ainda não está pronto.

Qual foi o conselho mais exagerado que já te deram quando você estava começando? Vale confessar o que você mesmo já deu.

<!-- ~1.230 caracteres, 0 emojis -->

## Sugestão de visual

- **Formato aprovado:** Tirinha / conversa (skill identidade-visual), desenhada como um chat genérico estilo Slack/Discord, sem marca de nenhum app. GIF/MP4 de 5 a 6 s; PNG estático do estado final como alternativa.
- **Paleta:** base com ciano `#25B5E8` (é um conceito geral, várias ferramentas). Fundo `#F5F6F3`, tinta `#26282E`, balões brancos com contorno de 3 px e sombra sólida de 6 px.
- **Etiqueta:** `HUMOR DE DADOS` em JetBrains Mono, CAIXA ALTA, só contorno.
- **Título (5 palavras):** "O conselho que escala sozinho", com marca-texto amarelo `#FFE14D` só em "escala" (trocadilho com escalar/escalabilidade). É o único ponto amarelo da arte.
- **Personagens (próprios e simples):** avatares geométricos com contorno tinta. O júnior é um círculo pequeno; quem responde são um quadrado, um triângulo e um hexágono, cada um maior que o anterior. Nomes em mono, cor de apoio: `junior`, `dev_a`, `dev_b`, `dev_c`.
- **Os 4 balões (texto exato):**
  1. `junior` (balão pequeno, à direita): "Como eu começo em engenharia de dados?"
  2. `dev_a` (balão pequeno, **fundo ciano**, texto tinta: é "a resposta certa" da paleta): "Aprende SQL."
  3. `dev_b` (balão médio, branco): "SQL é básico. Vai direto de Spark." Dentro, um chip em mono: `Spark`.
  4. `dev_c` (balão enorme, branco, ocupando quase metade da tela; é o soco): "Batch morreu. Vai de Kafka, Flink e data mesh em Kubernetes." Dentro, chips em mono empilhados e transbordando o balão: `Kafka` `Flink` `Kubernetes` `data mesh` `YAML`.
- **Como a escalada aparece:** cada balão é maior que o anterior, cada avatar é maior que o anterior e o número de chips de ferramenta cresce (0 → 1 → 5). Quando os balões grandes entram, eles empurram o balão ciano "Aprende SQL" para cima, quase espremido. Sobre a ideia dos logos crescendo: **não recomendo.** A skill proíbe logo maior que o título, permite uma ferramenta por arte e só tem cor e logo aprovados para Databricks e Airflow (Kafka, Flink e Kubernetes não estão em `assets/logos/`). Além disso, logo do Databricks ou do Airflow ficando enorme como "exagero" poderia soar como crítica às ferramentas que o Nasser mais quer mostrar. Os chips em texto mono fazem a mesma piada sem esses riscos.
- **Animação:** etiqueta e título visíveis desde o primeiro quadro. Os balões entram um por um (com "digitando..." rápido antes de cada um); o 4º entra por último e maior. **Momento de impacto:** depois do 4º balão, um ícone de alfinete em tinta com a etiqueta mono `FIXADA` bate sobre o pequeno balão ciano "Aprende SQL". Estado final parado por 2 s ou mais. Sem giros nem quiques.
- **Ponto a destacar:** o balão pequeno "Aprende SQL" sendo fixado enquanto o gigante ocupa a tela: o conselho certo é o menor.
- **Rodapé:** linha de contorno, nome do Nasser à esquerda e `in/nassersalim` à direita, sem círculo de foto (ainda não existe `assets/foto.jpg`).
- **Densidade:** ~30 palavras (título + 4 balões; os chips contam como rótulo). Nenhum número. Nada copiado das referências da raiz do projeto nem do post de inspiração (sem animais, sem quadrinho desenhado, sem a mesma estrutura de caça).

## Teste anti-queimada (o post toca indiretamente no trabalho atual, pela frase "sem um sênior por perto")

- [x] **Nada de "antes era ruim":** a frase não diz onde nem quando, não critica nenhum time e é usada de forma positiva (é o motivo de ele valorizar conselho no tamanho certo). Tirei o "desde 2025" para não ligar a frase ao emprego atual.
- [x] **Nenhum dado sensível:** nenhum sistema, empresa, volume ou pessoa. O "job que falha às 6h" é cenário genérico, não um caso real.
- [x] **Crédito justo:** não fala de colegas nem diminui ninguém.
- [x] **O chefe leria tranquilo:** é um post de humor sobre a comunidade, com uma posição técnica; nada sobre a empresa. (Ver pergunta 1, por segurança.)
- [x] **O nome da empresa não aparece.**

## Perguntas em aberto

1. **"Sem um sênior por perto":** você pediu essa perspectiva e eu a deixei genérica e sem data. Está confortável com seus colegas e gestor lendo essa frase? Se preferir zero risco, vira "Aprendi boa parte do que sei por conta própria".
2. **Sua experiência com o simples:** o post não afirma que você começou por SQL (sua trajetória passa por SAP e Databricks antes do SQL/PL/SQL no Oracle). Se quiser, posso trocar a frase por algo seu, tipo "o que mais me ensinou foi o SQL e PL/SQL no Oracle da Unimed", mas só se for verdade para você.
3. **Kafka/Flink/Kubernetes:** quer que elas entrem só como texto (como está) ou prefere incluir os logos e as cores na skill antes? A minha recomendação é ficar só no texto.
