# Especificação: UNESP Academic Portfolio Engine

## 1. Objetivo
Automatizar a curadoria e publicação de projetos acadêmicos (UNESP / PUC-PR) e estudos de caso UI/UX diretamente na estrutura HTML/CSS/JS existente de `unesp.peita.com.br`, substituindo conteúdos estáticos/placeholder por dados estruturados e validados.

## 2. Entradas
- Arquivos `.md` em `data/samples/` contendo título, instituição (`UNESP`, `PUC-PR` ou `Profissional`), contexto, metodologia científica, ferramentas UI/UX e resultados.
- Template HTML existente em `web/index.html`.

## 3. Processamento
1. **Sanitização LGPD (`src/parser.py`):** Remoção automática de e-mails, telefones e dados pessoais sensíveis antes do envio à IA.
2. **Curadoria Estruturada (`src/ai_curator.py`):** Extração via LLM com schema Pydantic garantindo rigor metodológico e clareza de portfólio.
3. **Injeção no Front-end (`src/html_injector.py`):** Renderização dos cards HTML compatíveis com o CSS existente e atualização controlada de `web/index.html` entre marcadores de comentário.

## 4. Saídas
- `output/<slug>.json`: Metadados estruturados e auditáveis do projeto.
- `web/index.html`: Arquivo principal atualizado pronto para deploy.

## 5. Casos de Erro
- Arquivo de rascunho vazio ou sem seção `Metodologia` -> lança `ValueError`.
- Marcadores HTML ausentes no `web/index.html` -> lança `ValueError` sem corromper o arquivo original.
- Falha na chave de API -> lança `EnvironmentError`.

## 6. Critérios de Aceite
- Nenhum dado pessoal sensível (PII) presente nos arquivos de saída.
- Preservação integral do CSS/JS e estrutura original de `web/index.html`.
- 100% dos testes unitários aprovados via `pytest`.