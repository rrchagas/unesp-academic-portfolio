import os
from typing import Literal
from pydantic import BaseModel, Field
from google import genai
from dotenv import load_dotenv

load_dotenv()


class PortfolioProject(BaseModel):
    title: str = Field(description="Título do projeto ou estudo de caso UI/UX")
    category: Literal["UNESP", "PUC-PR", "Profissional"] = Field(
        description="Seção do portfólio onde o projeto deve ser publicado"
    )
    subtitle: str = Field(description="Linha temática (ex: Metodologia & Ciência, Design UI/UX)")
    summary: str = Field(description="Resumo claro do problema e da solução desenvolvida")
    methodology: str = Field(description="Descrição do método científico ou processo de UX aplicado")
    tools: list[str] = Field(description="Ferramentas e competências (ex: Figma, Python, Pesquisa UX)")
    ai_disclosure: str = Field(
        default="Estudo de caso estruturado com apoio de IA e validado pelo autor."
    )


def curate_draft(sanitized_text: str) -> PortfolioProject:
    """Processa o rascunho sanitizado via Gemini e retorna objeto validado."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("Defina GEMINI_API_KEY no arquivo .env")

    client = genai.Client(api_key=api_key)
    prompt = (
        "Atue como curador acadêmico e de design UI/UX para o portfólio de Robson Chagas (UNESP). "
        "Estruture o projeto abaixo mantendo precisão científica e clareza visual:\n\n"
        f"{sanitized_text}"
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": PortfolioProject,
        },
    )
    return PortfolioProject.model_validate_json(response.text)
