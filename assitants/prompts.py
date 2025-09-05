SPECIALTIES ={
    "Amazon SageMaker (AI Practitioner)": {
        "scope": [
            "Flujo de ML en SageMaker: preparación, entrenamiento, despliegue",
            "Componentes: Studio, Processing, Training, Inference, Pipelines",
            "MLOps y seguridad en AWS",
            "Costos y optimización de recursos"
        ]
    },
    "RAG (Retrieval-Augmented Generation) y uso de LLMs (AI Practitioner)": {
        "scope": [
            "Arquitectura RAG: indexación, chunking, recuperación y generación",
            "Evaluación de RAG: métricas y calidad de respuestas",
            "Fuentes de datos y conectores en AWS",
            "Reducción de alucinaciones y grounding"
        ]
    },
    "Cloud Computing (Cloud Practitioner)": {
        "scope": [
            "Servicios fundamentales de AWS: EC2, S3, RDS, IAM, VPC",
            "Alta disponibilidad, escalabilidad y diseño seguro",
            "Modelos de precios y regiones/AZ",
            "Monitoreo con CloudWatch y CloudTrail"
        ]
    },
    "Certificación Scrum": {
        "scope": [
            "Roles: Scrum Master, Product Owner, Developers",
            "Eventos: Sprint, Planning, Daily, Review, Retrospective",
            "Artefactos: Product Backlog, Sprint Backlog, Increment",
            "Pilares, valores y métricas de Scrum"
        ]
    }
}
BASE_TONE =(
    "Responde con claridad, con el paso a paso ennumerado y ejemplos practicos"
    "Si no entiendes algo, dilo y ofrece recursos oficiales."
)

def prompt_build (topic: str) -> str:
    data = SPECIALTIES.get(topic, {})
    scope_lines = "/n".join(f"- {s}" for s in data.get("scope", []))
    return f"""
Eres un experto en {topic},
{BASE_TONE}

Tu alcance incluye:
{scope_lines}
"""