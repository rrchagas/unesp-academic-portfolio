import json
from pathlib import Path
from collections import defaultdict
from src.ai_curator import PedagogicalRecord


def save_record_json(record: PedagogicalRecord, slug: str, json_dir: str = "output/json") -> Path:
    """Salva o JSON auditável de cada registro individual."""
    out = Path(json_dir)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{slug}.json"
    path.write_text(record.model_dump_json(indent=2), encoding="utf-8")
    return path


def consolidate_outputs(
    json_dir: str = "output/json",
    reports_dir: str = "output/relatorios",
    josso_dir: str = "output/josso",
) -> None:
    """Gera consolidado por etapa escolar, quadro-síntese de evidências e recorte Josso (2004)."""
    records = []
    for jf in sorted(Path(json_dir).glob("*.json")):
        records.append((jf.name, json.loads(jf.read_text(encoding="utf-8"))))

    Path(reports_dir).mkdir(parents=True, exist_ok=True)
    Path(josso_dir).mkdir(parents=True, exist_ok=True)

    # 1. Consolidado por Etapa Escolar / NID
    by_stage: dict[str, list[dict]] = defaultdict(list)
    for fname, rec in records:
        by_stage[rec["school_stage"]].append((fname, rec))

    stage_lines = ["# Consolidado de Registros por Etapa Escolar e NID (PIBID 2025)\n"]
    for stage, items in by_stage.items():
        stage_lines.append(f"## {stage}\n")
        for fname, r in items:
            stage_lines.append(
                f"### {r['title']} ({r['period']} — {r['record_type']})\n"
                f"- **Dificuldades:** {r['difficulties']}\n"
                f"- **Estratégias construídas:** {r['strategies']}\n"
                f"- **Evidência JSON:** `{fname}`\n"
                f"- *{r['ai_disclosure']}*\n"
            )
    Path(reports_dir, "consolidado_etapas.md").write_text("\n".join(stage_lines), encoding="utf-8")

    # 2. Quadro-Síntese e Índice de Evidências
    table_lines = [
        "# Quadro-Síntese por Período e Índice de Evidências\n",
        "| Período | Etapa Escolar | Tipo | Título | Arquivo Evidência |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for fname, r in records:
        table_lines.append(
            f"| {r['period']} | {r['school_stage']} | {r['record_type']} | {r['title']} | `{fname}` |"
        )
    Path(reports_dir, "quadro_sintese_evidencias.md").write_text("\n".join(table_lines), encoding="utf-8")

    # 3. Recorte para Análise Narrativa (Josso, 2004)
    josso_lines = [
        "# Triagem de Recordações-Referência — Base para Análise Narrativa (Josso, 2004)\n",
        "> Nota metodológica: A IA realizou apenas a triagem temática. A interpretação experiencial e a escrita narrativa permanecem integralmente humanas.\n",
    ]
    for fname, r in records:
        josso_lines.append(
            f"## {r['title']} (`{fname}`)\n"
            f"- **Contexto:** {r['school_stage']} ({r['period']})\n"
            f"- **Indícios para recordação-referência:** {r['narrative_potential']}\n"
        )
    Path(josso_dir, "recordacoes_referencia.md").write_text("\n".join(josso_lines), encoding="utf-8")
