from rest_framework import serializers
from .models import Debtor, Operation


class OperationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Operation
        fields = ['id', 'type', 'amount', 'comment', 'created_at']
        read_only_fields = ['type']

    def validate_amount(self, amount):
        if amount <= 0:
            raise serializers.ValidationError('сумма должна быть больше нуля')
        return amount


class DebtorSerializer(serializers.ModelSerializer):
    balance = serializers.DecimalField(max_digits=14, decimal_places=2, read_only=True)

    class Meta:
        model = Debtor
        fields = ['id', 'name', 'phone', 'srok', 'balance', 'created_at']


class DebtorDetailSerializer(serializers.ModelSerializer):
    balance = serializers.DecimalField(max_digits=14, decimal_places=2, read_only=True)
    operations = OperationSerializer(many=True, read_only=True)

    class Meta:
        model = Debtor
        fields = ['id', 'name', 'phone', 'srok', 'balance', 'created_at', 'operations']
