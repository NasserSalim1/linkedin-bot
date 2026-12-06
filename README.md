# LinkedIn Bot

Agentes de IA (Claude Code) que sugerem ideias, escrevem rascunhos e criam os visuais dos meus posts no LinkedIn. Nada é publicado sem a minha aprovação.

## Como funciona

1. **pauteiro**: pesquisa novidades e sugere ideias de engajamento e de impacto (`ideas/`).
2. **redator-linkedin**: transforma a ideia em rascunho, com checklist de tom e de discrição (`drafts/`).
3. **designer-visual**: cria o PNG e o GIF seguindo a skill `identidade-visual` (`drafts/`).
4. **Prévia**: `python scripts/preview_feed.py <parte-do-nome>` gera `drafts/preview.html` simulando o post no feed.
5. Eu reviso e aprovo. A publicação automática ainda vai ser construída.

## Estrutura

```
CLAUDE.md                        contexto, estratégia e regras do projeto
.claude/agents/                  pauteiro, redator-linkedin, designer-visual
.claude/skills/identidade-visual paleta, fontes, formatos e tokens.css
assets/logos/                    logos oficiais das ferramentas
ideas/  drafts/                  ideias e rascunhos (texto + visual)
scripts/preview_feed.py          prévia local do feed
referencias/                     posts de outros criadores (local, fora do git)
```
