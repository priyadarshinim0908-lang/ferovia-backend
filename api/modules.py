# api/modules.py
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['POST'])
def yield_improvement_simulator(request):
    data = request.data
    base_yield = data.get("base_yield", 85)
    pH = data.get("pH", 6.8)
    temp = data.get("temperature", 37)
    inoculum = data.get("inoculum", 5)

    adjustment = 0
    if 6.5 <= pH <= 7.2:
        adjustment += 3
    if 35 <= temp <= 38:
        adjustment += 2
    if 3 <= inoculum <= 7:
        adjustment += 2

    improved_yield = min(base_yield + adjustment, 100)
    return Response({"predicted_yield": improved_yield, "recommendation": "Optimal range achieved"})


@api_view(['GET'])
def health_score_engine(request):
    yield_percent = float(request.GET.get("yield", 90))
    deviation = request.GET.get("deviation", "False") == "True"
    alerts = int(request.GET.get("alerts", 0))

    score = 100
    if yield_percent < 90:
        score -= 10
    if deviation:
        score -= 15
    score -= 5 * alerts

    return Response({"health_score": max(score, 0)})
