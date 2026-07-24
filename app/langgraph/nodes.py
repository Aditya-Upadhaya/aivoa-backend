from app.services.ai_service import analyze_complaint
from app.services.completeness_service import check_completeness
from app.services.capa_service import generate_capa


def analyze_node(state):

    result = analyze_complaint(state["complaint"])

    state["category"] = result["category"]
    state["risk"] = result["risk_level"]
    state["summary"] = result["summary"]

    return state


def completeness_node(state):

    result = check_completeness(state["complaint"])

    state["completeness"] = result

    return state


def capa_node(state):

    result = generate_capa(
        state["complaint"],
        state["category"],
        state["risk"]
    )

    state["capa"] = result

    return state