from pathlib import Path
from src.parser import load_field_record
from src.ai_curator import curate_field_record
from src.consolidator import save_record_json, consolidate_outputs


def main() -> None:
    samples_dir = Path("data/samples")
    for md_file in sorted(samples_dir.glob("*.md")):
        clean_text = load_field_record(str(md_file))
        record = curate_field_record(clean_text)
        save_record_json(record, slug=md_file.stem)
        print(f"[OK] Processado: {md_file.name} -> {record.school_stage}")

    consolidate_outputs()
    print("[OK] Saídas consolidadas geradas em output/relatorios/ e output/josso/.")


if __name__ == "__main__":
    main()
