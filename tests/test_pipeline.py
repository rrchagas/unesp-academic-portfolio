import pytest
from src.parser import sanitize_field_record, load_field_record
from src.consolidator import consolidate_outputs


def test_anonymizes_school_and_student_names():
    raw = "Na Escola Estadual Modelo, o aluno Gabriel conversou com a supervisora Carla (teste@unesp.br)."
    clean = sanitize_field_record(raw)
    assert "Gabriel" not in clean
    assert "Carla" not in clean
    assert "Modelo" not in clean
    assert "teste@unesp.br" not in clean
    assert "[ESTUDANTE_ANON]" in clean


def test_missing_context_raises_value_error(tmp_path):
    bad_file = tmp_path / "sem_contexto.md"
    bad_file.write_text("# Anotação solta sem identificação.", encoding="utf-8")
    with pytest.raises(ValueError, match="Identificação de contexto"):
        load_field_record(str(bad_file))


def test_consolidate_outputs_generates_all_reports(tmp_path):
    json_dir = tmp_path / "json"
    rep_dir = tmp_path / "relatorios"
    josso_dir = tmp_path / "josso"
    json_dir.mkdir()

    (json_dir / "reg01.json").write_text(
        '{"title": "Regência Quadra", "period": "2025-S1", '
        '"school_stage": "Fundamental - Anos Iniciais", "record_type": "Regência", '
        '"difficulties": "Dispersão inicial", "strategies": "Rodas de diálogo", '
        '"narrative_potential": "Construção da autoridade docente", '
        '"ai_disclosure": "Apoio de IA"}',
        encoding="utf-8",
    )

    consolidate_outputs(str(json_dir), str(rep_dir), str(josso_dir))
    assert (rep_dir / "consolidado_etapas.md").exists()
    assert (rep_dir / "quadro_sintese_evidencias.md").exists()
    assert (josso_dir / "recordacoes_referencia.md").exists()
