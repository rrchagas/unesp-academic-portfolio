import re
from pathlib import Path


def sanitize_field_record(text: str) -> str:
    """Anonimiza PII e identificadores escolares em diários de campo (LGPD)."""
    text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[EMAIL_REMOVIDO]', text)
    text = re.sub(r'\+?\d{1,3}\s?\(?\d{2,3}\)?\s?\d{4,5}-?\d{4}', '[TELEFONE_REMOVIDO]', text)
    # Anonimiza menções explícitas a nomes após marcadores comuns de diário
    text = re.sub(r'(?i)(aluno|estudante|aluna)\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+', r'\1 [ESTUDANTE_ANON]', text)
    text = re.sub(r'(?i)(escola|e\.e\.|emef)\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][\w\s]+', '[ESCOLA_ANON]', text)
    text = re.sub(r'(?i)(professor|professora|supervisor|supervisora|colega)\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+', r'\1 [DOCENTE_ANON]', text)
    return text


def load_field_record(file_path: str) -> str:
    """Lê um registro do PIBID, valida contexto/atividade e aplica anonimização."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Registro não encontrado: {file_path}")

    content = path.read_text(encoding="utf-8").strip()
    if not content:
        raise ValueError("O arquivo de registro está vazio.")

    has_context = any(k in content.lower() for k in ("contexto", "atividade", "regência", "observação", "nid"))
    if not has_context:
        raise ValueError("Identificação de contexto ou atividade ausente no registro.")

    return sanitize_field_record(content)
