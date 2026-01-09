from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.utils.timezone import now
from .serializers import IncidentReportSerializer


class SecureTestView(APIView):
    """
    Endpoint protegido de prueba para verificar autenticación JWT
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            "message": "Acceso autorizado",
            "user": request.user.username,
            "authenticated": True
        })


class IncidentAnalysisView(APIView):
    """
    Endpoint protegido que simula análisis con IA Generativa
    para denuncias éticas / compliance
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # --- Validación completa con serializer ---
        serializer = IncidentReportSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"error": "Invalid request format", "details": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST
            )

        data = serializer.validated_data
        incident_type = data["incident"]["type"]
        offender = data["people"]["offender"]

        # --- Simulación IA Generativa ---
        risk_matrix = {
            "fraud": ("ALTO", "Posible conflicto de interés y fraude corporativo."),
            "harassment": ("MEDIO", "Conducta inapropiada con posible impacto legal."),
            "discrimination": ("MEDIO", "Riesgo de incumplimiento normativo."),
            "theft": ("ALTO", "Posible delito penal."),
            "other": ("BAJO", "Riesgo limitado.")
        }

        risk_level, ai_summary = risk_matrix.get(
            incident_type.lower(),
            ("BAJO", "Análisis preliminar sin riesgo crítico.")
        )

        ai_recommendation = (
            "Escalar al comité de ética, preservar evidencia y "
            "activar protocolo interno de investigación."
            if risk_level in ["ALTO", "MEDIO"]
            else "Registrar y monitorear el caso."
        )

        # --- Respuesta final en JSON EXACTO para la APP ---
        response = {
            "date": data["date"].strftime("%Y-%m-%d %H:%M:%S"),
            "anonymous": data["anonymous"],
            "channel": data["channel"],
            "reporter": data["reporter"],
            "people": {
                "offender": offender
            },
            "incident": data["incident"],
            "location": data.get("location", {}),
            "evidence": data.get("evidence", {}),
            "analysis_date": now().strftime("%Y-%m-%d %H:%M:%S"),
            "ai_engine": "EthicsAI v1.0 (simulated)",
            "risk_level": risk_level,
            "summary": ai_summary,
            "recommendation": ai_recommendation,
            "confidence_score": 0.87
        }

        return Response(response, status=status.HTTP_200_OK)
