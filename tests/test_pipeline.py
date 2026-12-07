import pytest
from src.parser import sanitize_pii, load_draft
from src.html_injector import update_site_html


def test_lgpd_sanitization():
    texto = "E-mail: teste@unesp.br e tel: +55 14 99999-0000"
    limpo = sanitize_pii(texto)
    assert "teste@unesp.br" not in limpo
    assert "99999-0000" not in limpo


def test_missing_methodology_raises_error(tmp_path):
    arquivo = tmp_path / "incompleto.md"
    arquivo.write_text("# Apenas ideias de interface", encoding="utf-8")
    with pytest.raises(ValueError, match="Rigor metodológico ausente"):
        load_draft(str(arquivo))


def test_html_injection_preserves_existing_template(tmp_path):
    fake_html = tmp_path / "index.html"
    fake_html.write_text(
        "<html><body><h1>RRCHAGAS</h1><!-- START_PORTFOLIO_UNESP --><!-- END_PORTFOLIO_UNESP --></body></html>",
        encoding="utf-8",
    )
    out_dir = tmp_path / "output"
    out_dir.mkdir()
    (out_dir / "p1.json").write_text(
        '{"title": "Teste UX", "category": "UNESP", "subtitle": "Ciência", '
        '"summary": "Resumo", "methodology": "Método X", "tools": ["Figma"], '
        '"ai_disclosure": "Gerado com IA"}',
        encoding="utf-8",
    )

    update_site_html(str(fake_html), str(out_dir), "UNESP", "PORTFOLIO_UNESP")
    resultado = fake_html.read_text(encoding="utf-8")
    assert "<h1>RRCHAGAS</h1>" in resultado
    assert "Teste UX" in resultado
