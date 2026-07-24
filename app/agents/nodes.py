from .complaint_graph import ComplaintState


def analyze_node(state: ComplaintState):

    complaint = state["complaint"]

    print("Complaint received:", complaint)

    # We'll replace this with your Groq code
    return {
        "complaint": complaint,
        "summary": "",
        "category": "",
        "risk": ""
    }