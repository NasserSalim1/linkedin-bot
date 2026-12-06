STATUS: post de exemplo, NÃO publicar

# Rascunho: 3 ganhos de trocar git pull em produção por uma esteira de CI/CD

- **Data:** 2026-12-06
- **Ideia de origem:** ideas/2026-12-06-ideias.md, ideia 4 (reescrita como aprendizado técnico, sem referência ao trabalho atual)
- **Formato:** texto + imagem (PNG 1080x1350) ou GIF curto
- **Status:** v3, post de teste. Não publicar nem agendar.

## Ângulo (1 linha)

Aprendizado técnico em primeira pessoa: os 3 ganhos (confiabilidade, agilidade, menos risco) de trocar o deploy com git pull na mão por uma esteira de CI/CD no GitHub Actions. Não diz onde nem quando isso aconteceu.

## Post

Já fiz deploy de pipeline com git push na main e git pull na mão, direto no servidor de produção. Trocar isso por uma esteira de CI/CD foi uma das mudanças que mais valeram a pena para mim. Três ganhos que eu senti:

1. Confiabilidade. Na esteira, feita com GitHub Actions, rodam testes unitários com pytest e testes de SQL e de dados. Se um teste falha, nada sobe. Erro bobo para de chegar em produção. Exemplo: um valor fixo no código, tipo um telefone ou um e-mail, vira variável de ambiente, e isso é conferido na hora do deploy.

2. Agilidade. Um deploy que podia levar talvez meio período virou abrir a PR, fazer o merge na main e pronto. Uns 5 minutinhos.

3. Menos risco. Deploy manual é chato e arriscado: você entra num servidor onde rodam outras aplicações e scripts, tomando cuidado para não fechar nada sem querer. Com a esteira, não preciso mais entrar lá para subir código.

O que eu levo disso: CI/CD não é luxo de time grande. Se tem código indo para produção, vale ter uma esteira, mesmo que ela comece pequena.

Se você também já fez deploy com git pull em produção, sabe exatamente do que eu estou falando.

## Sugestão de visual

- **Formato aprovado:** Comparação (X vs Y lado a lado), da skill identidade-visual. Funciona como PNG estático ou como GIF: as linhas do lado "esteira" entram uma por uma, com o estado final parado por 2 s ou mais.
- **Etiqueta:** `BOA PRÁTICA` (não `CASO REAL`, para não remeter a um trabalho específico).
- **Título (até 8 palavras):** "git pull na mão vs esteira", com marca-texto amarelo só em "esteira".
- **Conteúdo:** duas colunas com 3 linhas, uma por ganho.
  - Esquerda, "git pull na mão" (concreto `#D6DBDB`): "entrar no servidor" / "erro bobo pode subir" / "~meio período".
  - Direita, "esteira de CI/CD" (lado recomendado em ciano `#25B5E8`): "PR + merge na main" / "teste falhou, nada sobe" / "~5 minutos".
  - "PR", "merge" e "main" em JetBrains Mono.
- **Ponto a destacar:** "teste falhou, nada sobe".
- **Dados:** os tempos são estimativas do próprio Nasser e aparecem com "~". Não fazer gráfico de barras com eles.
- **Rodapé:** só o nome e `in/nassersalim` (ainda não existe `assets/foto.jpg`).
- Cerca de 25 palavras na arte. Nada copiado das referências da raiz do projeto.

## Perguntas em aberto

Nenhuma.
