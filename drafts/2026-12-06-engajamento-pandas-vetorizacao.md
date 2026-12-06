STATUS: teste, NÃO publicar

# Rascunho: vetoriza o pandas antes de trocar de ferramenta

- **Data:** 2026-12-06
- **Tipo de conteúdo:** ENGAJAMENTO
- **Ideia de origem:** pedido direto (tema: vetorização no pandas/GeoPandas, com o resultado confirmado em "Projetos e resultados" do CLAUDE.md)
- **Formato:** texto + GIF/MP4 curto (ou PNG 1080x1350 estático)
- **Status:** v1, post de teste. Não publicar nem agendar.

## Ângulo (1 linha)

Posição que dá para discordar: antes de migrar para Polars ou PySpark, vetorize o pandas. O resultado real (35,3 s para 5,6 s) prova o ponto, um exemplo genérico ensina a ideia e a pergunta final abre o debate pandas x Polars x PySpark.

## Post

Antes de migrar seu pipeline para Polars ou PySpark, tenta uma coisa: tirar o loop do pandas.

Num pipeline em produção (MongoDB → Oracle), vetorizar as operações pandas e GeoPandas levou o tempo de 35,3 s para 5,6 s, 6,3x mais rápido, e os picos de memória de até 4,5 GB sumiram. Mesma biblioteca, nenhuma ferramenta nova.

A ideia, num exemplo bem simples (ilustrativo, não é o código real):

```python
# linha por linha
for i, row in df.iterrows():
    df.at[i, "total"] = row["qtd"] * row["preco"]

# vetorizado
df["total"] = df["qtd"] * df["preco"]
```

No primeiro, o Python visita linha por linha. No segundo, a coluna inteira vai para o NumPy, que faz a conta em código compilado. No GeoPandas vale o mesmo: operar na coluna de geometria inteira, não geometria por geometria.

Minha posição: muita gente troca de ferramenta antes de testar o que o próprio pandas já entrega vetorizado. Polars e Spark têm o seu lugar, mas eu vetorizaria primeiro.

E você: quando o pandas fica lento, vetoriza ou já pula para Polars/PySpark? E qual foi o .apply que mais te custou caro?

<!-- ~1.150 caracteres, 0 emojis. No LinkedIn o bloco de código vira texto puro: manter a indentação com espaços ao colar. -->

## Sugestão de visual

- **Formato aprovado:** Código antes × depois (diff), da skill identidade-visual. Ideal como GIF/MP4 de 5 a 6 s; funciona também como PNG estático no estado final.
- **Paleta:** base com ciano `#25B5E8`. Python/pandas não está na tabela de cores da skill, então nada de cor de ferramenta. Sem logo no topo direito (não existe `assets/logos/pandas.*`; veja perguntas em aberto).
- **Etiqueta:** `PYTHON` ou `BOA PRÁTICA` em mono, CAIXA ALTA, só contorno (o amarelo fica reservado ao resultado). Evitar `CASO REAL`, para não puxar o foco para o trabalho atual.
- **Título (até 8 palavras):** "Tira o loop do pandas", com marca-texto amarelo só em "loop".
  - Ajuste: como o amarelo marca **um** ponto por arte e o momento de impacto é o número, a alternativa é deixar o título sem marca-texto e pôr o amarelo só no "5,6 s". Recomendo a alternativa (veja "Ponto a destacar").
- **Subtítulo (apoio `#64676D`):** "exemplo ilustrativo".
- **Conteúdo:** caixa branca com contorno de 3 px e sombra sólida de 6 px, código em JetBrains Mono (mín. 26 px):
  - Linhas `-` em vermelho `#D64545` (uso permitido em diff): o `for ... iterrows()` e o `df.at[...]`.
  - Linha `+` em verde `#1E8A5A`: `df["total"] = df["qtd"] * df["preco"]`.
  - Abaixo da caixa, o contador de tempo: "35,3 s" (concreto `#D6DBDB`, o "antes") → "5,6 s" (amarelo `#FFE14D`, texto tinta), com "6,3x" pequeno em ciano ao lado.
- **Animação:** título, etiqueta e subtítulo visíveis desde o primeiro quadro. As linhas vermelhas aparecem, são riscadas e trocadas pela linha verde. Em seguida o contador desce de 35,3 s até 5,6 s e **fecha** no 5,6 s com o marca-texto amarelo acendendo (momento de impacto). Estado final parado por 2 s ou mais. Sem giros nem quiques.
- **Ponto a destacar:** o "5,6 s" fechando em amarelo.
- **Dados:** só os números reais do Nasser (35,3 s, 5,6 s, 6,3x). O pico de 4,5 GB fica só no texto, para a arte ter uma ideia só.
- **Rodapé:** linha de contorno, nome do Nasser à esquerda e `in/nassersalim` à direita, sem círculo de foto (ainda não existe `assets/foto.jpg`).
- Cerca de 20 palavras na arte, sem contar o código. Nada copiado das referências da raiz do projeto.

## Teste anti-queimada (trabalho atual)

- [x] **Nada de "antes era ruim":** o post não diz que o código estava ruim nem descreve o que faltava. Fala do ganho da vetorização e o enquadra como aprendizado técnico geral. A frase "muita gente troca de ferramenta antes de testar..." fala de forma genérica sobre a comunidade, não sobre o time.
- [x] **Nenhum dado sensível:** nada de fazenda, frota, GPS, volumes, clientes ou nomes internos. MongoDB e Oracle são produtos de mercado, não sistemas internos. O código é genérico (`qtd`, `preco`) e está rotulado como ilustrativo.
- [x] **Crédito justo:** o resultado está no currículo do Nasser como trabalho dele, e o texto usa uma voz impessoal ("vetorizar as operações levou..."), sem diminuir ninguém.
- [x] **O chefe leria tranquilo:** é um ganho de performance mostrado como boa prática; o gestor leria com orgulho ou indiferença.
- [x] **O nome da empresa não aparece.**

## Perguntas em aberto

1. **Qual foi a técnica exata?** O post só afirma "vetorizar as operações pandas/GeoPandas". Se você trocou `iterrows`, `.apply` com lambda, geometria por geometria no GeoPandas ou outra coisa, dá para ajustar o exemplo para ficar mais fiel (continuando genérico) e escrever "foi isso que eu fiz".
2. **"MongoDB → Oracle" pode ficar?** São produtos de mercado e estão no seu currículo, mas, se preferir zero pista da stack atual, vira "num pipeline em produção".
3. **Logo do pandas:** não existe em `assets/logos/`. Quer incluir (a partir do guia de marca oficial) ou a arte fica sem logo, como está?
4. **Etiqueta:** `PYTHON` ou `BOA PRÁTICA`?
