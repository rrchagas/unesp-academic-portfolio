import re
from pathlib import Path


def sanitize_pii(text: str) -> str:
    """Remove e-mails e telefones para conformidade com a LGPD."""
    text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[EMAIL_REMOVIDO]', text)
    text = re.sub(r'\+?\d{1,3}\s?\(?\d{2,3}\)?\s?\d{4,5}-?\d{4}', '[TELEFONE_REMOVIDO]', text)
    return text


def load_draft(file_path: str) -> str:
    """Lê o rascunho em Markdown, valida a presença de metodologia e sanitiza dados."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

    content = path.read_text(encoding="utf-8").strip()
    if not content:
        raise ValueError("O arquivo de rascunho está vazio.")

    if "metodologia" not in content.lower():
        raise ValueError("Rigor metodológico ausente: adicione uma seção 'Metodologia'.")

    return sanitize_pii(content)


import re
from pathlib import Path


def sanitize_pii(text: str) -> str:
    """Remove e-mails e telefones para conformidade com a LGPD."""
    text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[EMAIL_REMOVIDO]', text)
    text = re.sub(r'\+?\d{1,3}\s?\(?\d{2,3}\)?\s?\d{4,5}-?\d{4}', '[TELEFONE_REMOVIDO]', text)
    return text


def load_draft(file_path: str) -> str:
    """Lê o rascunho em Markdown, valida a presença de metodologia e sanitiza dados."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

    content = path.read_text(encoding="utf-8").strip()
    if not content:
        raise ValueError("O arquivo de rascunho está vazio.")

    if "metodologia" not in content.lower():
        raise ValueError("Rigor metodológico ausente: adicione uma seção 'Metodologia'.")

    return sanitize_pii(content)
