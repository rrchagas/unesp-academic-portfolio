# AGENTS.md - Limites Operacionais e Segurança

## Escopo de Atuação
- Código Python restrito a `src/`, `tests/` e `main.py`.
- Em `web/`, edições permitidas apenas entre `<!-- START_PORTFOLIO_* -->` e `<!-- END_PORTFOLIO_* -->`, sem alterar CSS ou scripts globais.

## Skills Ativas
- Seguir obrigatoriamente `.agents/skills/anonimizacao-escolar/SKILL.md` em qualquer manipulação de registros do PIBID.

## Segurança e LGPD
- **PROIBIDO** ler, modificar ou expor `.env`.
- **PROIBIDO** usar dados pessoais reais em testes ou amostras públicas.

## Padrões Técnicos
- Tipagem estática (`typing`), validação estrita via `pydantic` e campo `ai_disclosure` obrigatório.
