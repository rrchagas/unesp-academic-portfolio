import os
from typing import Literal
from pydantic import BaseModel, Field
from google import genai
from dotenv import load_dotenv

load_dotenv()


class PedagogicalRecord(BaseModel):
    title: str = Field(description="Título descritivo do registro pedagógico")
    period: str = Field(description="Período ou data aproximada (ex: 2025-S1, Maio/2025)")
    school_stage: Literal[
        "Fundamental - Anos Iniciais",
        "Fundamental - Anos Finais",
        "Ensino Médio",
        "Encontros NID / Formação",
    ] = Field(description="Etapa escolar ou frente formativa do PIBID")
    record_type: Literal["Observação", "Regência", "Reunião NID", "Evento/Seminário"]
    difficulties: str = Field(description="Dificuldades pedagógicas ou organizacionais identificadas")
    strategies: str = Field(description="Estratégias didáticas construídas pelo pibidiano")
    narrative_potential: str = Field(
        description="Síntese de indícios formativos para posterior interpretação humana sob Josso (2004)"
    )
    ai_disclosure: str = Field(
        default="Triagem e estruturação apoiadas por IA; interpretação narrativa integralmente humana."
    )


def curate_field_record(sanitized_text: str) -> PedagogicalRecord:
    """Estrutura registro anonimizado do PIBID via Gemini com schema Pydantic."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("GEMINI_API_KEY não configurada no arquivo .env")

    client = genai.Client(api_key=api_key)
    prompt = (
        "Atue como assistente de organização documental acadêmica do PIBID de Educação Física (UNESP Bauru). "
        "Estruture o registro já anonimizado abaixo sem inventar fatos ou nomes:\n\n"
        f"{sanitized_text}"
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": PedagogicalRecord,
        },
    )
    return PedagogicalRecord.model_validate_json(response.text)
