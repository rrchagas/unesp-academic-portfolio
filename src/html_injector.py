import json
import re
from pathlib import Path
from src.ai_curator import PortfolioProject


def save_project_json(project: PortfolioProject, slug: str, output_dir: str = "output") -> Path:
    """Salva o JSON estruturado do projeto na pasta output/."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    file_path = out / f"{slug}.json"
    file_path.write_text(project.model_dump_json(indent=2), encoding="utf-8")
    return file_path


def build_html_card(data: dict) -> str:
    """Gera o bloco HTML de um projeto para inserção no layout existente."""
    tools_badges = " ".join(f'<span class="skill-badge">{t}</span>' for t in data.get("tools", []))
    return f"""  <article class="project-item" data-category="{data['category']}">
    <span class="project-subtitle">{data['category']} — {data['subtitle']}</span>
    <h3 class="project-title">{data['title']}</h3>
    <p class="project-summary">{data['summary']}</p>
    <div class="project-methodology">
      <strong>Metodologia &amp; Ciência:</strong> {data['methodology']}
    </div>
    <div class="project-tools">{tools_badges}</div>
    <p class="ai-transparency"><small>{data['ai_disclosure']}</small></p>
  </article>"""


def update_site_html(
    html_file: str = "web/index.html",
    output_dir: str = "output",
    category: str = "UNESP",
    marker: str = "PORTFOLIO_UNESP",
) -> None:
    """Atualiza a seção correspondente no web/index.html com todos os JSONs da categoria."""
    target = Path(html_file)
    if not target.exists():
        raise FileNotFoundError(f"HTML não encontrado em: {html_file}")

    cards = []
    for jf in sorted(Path(output_dir).glob("*.json")):
        item = json.loads(jf.read_text(encoding="utf-8"))
        if item.get("category") == category:
            cards.append(build_html_card(item))

    content = target.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"(<!-- START_{marker} -->).*?(<!-- END_{marker} -->)",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Marcador <!-- START_{marker} --> não encontrado em {html_file}")

    rendered_block = "\n".join(cards)
    new_content = pattern.sub(rf"\1\n{rendered_block}\n  \2", content)
    target.write_text(new_content, encoding="utf-8")
