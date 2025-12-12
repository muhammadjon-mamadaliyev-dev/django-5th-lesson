from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import ListAPIView

from .models import Test, YuborilganTest
from .serialisers import (
    TestSerializer,
    SavolSerializer,
    YuborilganTestSerializer
)


class TestViewSet(ModelViewSet):
    queryset = Test.objects.all()
    serializer_class = TestSerializer
    permission_classes = (IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(yaratuvchi=self.request.user)


class SavolYaratishAPIView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request, test_id):
        try:
            test = Test.objects.get(pk=test_id)
        except Test.DoesNotExist:
            return Response({"xato": "Bunday test mavjud emas!"}, status=404)

        ser = SavolSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        ser.save(test=test)

        return Response(ser.data, status=201)


class TestYuborishAPIView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request, test_id):
        try:
            test = Test.objects.get(id=test_id)
        except Test.DoesNotExist:
            return Response({"xato": "Test topilmadi!"}, status=404)

        serializer = YuborilganTestSerializer(
            data=request.data,
            context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        serializer.save(test=test)

        return Response(serializer.data, status=201)


class NatijalarAPIView(ListAPIView):
    queryset = YuborilganTest.objects.all()
    serializer_class = YuborilganTestSerializer