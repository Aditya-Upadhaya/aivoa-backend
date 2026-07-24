from app.langgraph.graph import graph

result = graph.invoke(
    {
        "complaint": "Customer reported broken tablets in blister pack."
    }
)

print(result)