from rest_framework import viewsets

from the_app import models
from the_app import serializers


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = models.Invoice.objects.all()
    serializer_class = serializers.InvoiceSerializer
    ordering_fields = ["name"]
