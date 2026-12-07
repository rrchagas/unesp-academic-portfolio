# Pipeline de Documentação Pedagógica com IA (PIBID — UNESP Bauru)

Artefato computacional desenvolvido no curso *Desenvolvimento de Projetos com Inteligência Artificial* (UNESP) para anonimização, triagem estruturada e consolidação de registros de campo do PIBID (Educação Física, 2025).

## Estrutura do Repositório
- `docs/specs/project_spec.md`: Especificação orientada a documentos (SDD).
- `AGENTS.md` e `.agents/skills/`: Harness e skill de anonimização escolar.
- `src/`: Módulos de sanitização LGPD (`parser.py`), curadoria estruturada (`ai_curator.py`) e consolidação (`consolidator.py`).
- `tests/`: Testes unitários com dados sintéticos executáveis via `pytest`.

## Como Executar
1. Ative o ambiente virtual: `source .venv/bin/activate`
2. Instale dependências: `python -m pip install -r requirements.txt`
3. Configure `GEMINI_API_KEY` no arquivo `.env`
4. Execute os testes: `python -m pytest -v`
5. Rode o pipeline: `python main.py`
