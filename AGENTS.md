# AGENTS.md - Regras e Limites de Desenvolvimento

## Escopo de Atuação
- Código Python restrito a `src/`, `tests/` e `main.py`.
- No front-end (`web/`), o agente só pode inserir conteúdo dentro dos blocos delimitados por `<!-- START_PORTFOLIO_* -->` e `<!-- END_PORTFOLIO_* -->`. É proibido alterar arquivos CSS ou scripts globais sem solicitação explícita.

## Segurança e LGPD
- **PROIBIDO** ler ou expor o conteúdo de `.env`.
- **PROIBIDO** usar dados pessoais reais (ex: telefones, endereços residenciais ou e-mails privados) nos arquivos de teste ou amostras públicas.

## Padrões Técnicos
- Usar tipagem estática (`typing`) e validação com `pydantic`.
- Todo conteúdo gerado por IA deve carregar o campo `ai_disclosure`.