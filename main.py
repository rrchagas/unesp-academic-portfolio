from src.parser import load_draft
from src.ai_curator import curate_draft
from src.html_injector import save_project_json, update_site_html


def main() -> None:
    draft_path = "data/samples/pesquisa_unesp.md"
    slug = "design-metodologia-unesp"

    clean_text = load_draft(draft_path)
    project = curate_draft(clean_text)
    save_project_json(project, slug=slug)

    marker_map = {
        "UNESP": "PORTFOLIO_UNESP",
        "PUC-PR": "PORTFOLIO_PUCPR",
        "Profissional": "PORTFOLIO_PROFISSIONAL",
    }
    update_site_html(
        html_file="web/index.html",
        category=project.category,
        marker=marker_map[project.category],
    )
    print(f"[OK] Projeto '{project.title}' publicado na seção {project.category} de web/index.html.")


# Entrypoint WSGI mínimo caso a Vercel inspecione o main.py
def app(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain; charset=utf-8")])
    return [b"UNESP Academic Portfolio Engine ativo."]


if __name__ == "__main__":
    main()
