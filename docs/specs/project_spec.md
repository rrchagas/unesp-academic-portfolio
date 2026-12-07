# Especificação: Pipeline de Documentação Pedagógica com IA (PIBID UNESP Bauru)

## 1. Objetivo
Automatizar a anonimização, a organização e a triagem estruturada dos registros do corpus PIBID (2025 — NID de Educação Física, UNESP Bauru), gerando produtos reutilizáveis em relatórios acadêmicos, no portfólio profissional e na análise narrativa (Josso, 2004).

## 2. Entradas
- Arquivos `.md` ou `.txt` em `data/samples/` contendo diários de campo (observações e regências), portfólio, cronogramas e registros das dinâmicas semanais do NID.

## 3. Processamento em 3 Etapas
1. **Sanitização e Anonimização (`src/parser.py`):** Remoção automática de nomes de alunos, escolas, colegas, e-mails e telefones antes de qualquer envio à IA.
2. **Curadoria Estruturada (`src/ai_curator.py`):** Extração via `google-genai` com schema Pydantic (etapa escolar, tipo de registro, dificuldades encontradas, estratégias construídas e potencial de recordação-referência).
3. **Consolidação (`src/consolidator.py`):** Geração de saídas estruturadas para revisão humana.

## 4. Saídas Esperadas
- `output/json/<slug>.json`: JSON estruturado e auditável por registro.
- `output/relatorios/consolidado_etapas.md`: Documentos consolidados por etapa escolar (Fundamental Anos Iniciais, Fundamental Anos Finais, Ensino Médio e Encontros NID).
- `output/relatorios/quadro_sintese_evidencias.md`: Quadro-síntese por período e índice de evidências para relatórios.
- `output/josso/recordacoes_referencia.md`: Sínteses separadas para análise interpretativa humana sob Josso (2004).

## 5. Erros e Critérios de Aceite
- **Erros:** Arquivo vazio ou sem identificação de contexto/atividade lança `ValueError`; ausência da `GEMINI_API_KEY` lança `EnvironmentError`.
- **Critérios de Aceite:** Zero nomes reais ou PII nas saídas; validação integral via Pydantic; campo `ai_disclosure` presente; 100% dos testes unitários aprovados no `pytest`.
