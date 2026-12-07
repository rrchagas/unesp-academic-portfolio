---
name: anonimizacao-escolar
description: Regras obrigatórias de sanitização e anonimização de diários de campo escolares do PIBID antes de processamento por IA ou versionamento.
---
# Skill: Anonimização de Registros Escolares (LGPD / Ética UNESP)

1. **Substituição de Entidades:** Nunca manter nomes próprios de estudantes, professores supervisores, colegas pibidianos ou nomes oficiais de escolas públicas/privadas. Substituir por `[ESTUDANTE_ANON]`, `[DOCENTE_ANON]`, `[COLEGAS_ANON]` e `[ESCOLA_ANON]`.
2. **Dados de Contato e Localização:** Remover telefones, e-mails, CPFs e endereços completos.
3. **Validação Pré-API:** Nenhum texto bruto pode ser enviado ao SDK `google-genai` sem passar antes pela função `sanitize_field_record()`.
4. **Rastreabilidade:** Toda saída estruturada deve conter `ai_disclosure` declarando que a triagem teve apoio de IA e que a interpretação narrativa (Josso, 2004) é humana.
