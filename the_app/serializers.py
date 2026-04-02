import drf_writable_nested
from rest_framework import serializers

from the_app import models


class InvoiceLineSerializer(drf_writable_nested.NestedUpdateMixin):
    class Meta:
        model = models.InvoiceLine
        fields = ["id", "name", "amount"]


class InvoiceSerializer(drf_writable_nested.NestedUpdateMixin):
    invoice_lines = InvoiceLineSerializer(many=True, required=False)

    class Meta:
        model = models.Invoice
        fields = ["id", "name", "invoice_lines"]
