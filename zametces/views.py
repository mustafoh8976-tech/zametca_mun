from .models import Debtor
from .serializers import DebtorSerializer, DebtorDetailSerializer, OperationSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet


class DebtorViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Debtor.objects.filter(user=self.request.user).prefetch_related('operations')

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return DebtorDetailSerializer
        return DebtorSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PlusAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, pk):
        debtor = Debtor.objects.filter(id=pk, user=request.user).first()
        if not debtor:
            return Response({'error': 'должник не найден'})
        serializer = OperationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(debtor=debtor, type='plus')
            return Response(DebtorDetailSerializer(debtor).data)
        return Response(serializer.errors)


class MinusAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, pk):
        debtor = Debtor.objects.filter(id=pk, user=request.user).first()
        if not debtor:
            return Response({'error': 'должник не найден'})
        serializer = OperationSerializer(data=request.data)
        if serializer.is_valid():
            if serializer.validated_data['amount'] > debtor.balance:
                return Response({'error': f'нельзя вернуть больше долга, сейчас долг {debtor.balance}'})
            serializer.save(debtor=debtor, type='minus')
            return Response(DebtorDetailSerializer(debtor).data)
        return Response(serializer.errors)
