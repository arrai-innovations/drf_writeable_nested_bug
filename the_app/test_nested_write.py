from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from the_app import models


class TestIssue(TestCase):
    def test_new_inline_survives(self):
        """
        Submitting multipart data that keeps an existing inline AND adds a new one must
        leave both lines in the database.

        1. update_or_create_reverse_relations creates NewLine (pk=Y) and writes
           data['pk'] = Y into its own copy of the parsed list.
        2. delete_reverse_relations_if_need re-parses the QueryDict and gets a
           fresh list where NewLine still has no pk, so current_ids = [existing_pk].
           The query deletes everything whose pk is not in [existing_pk], which
           includes the just-created NewLine.
        """
        # user = self.users["invoice_updater@example.com"]
        # api_client.force_authenticate(user=user)

        invoice = models.Invoice.objects.create(name="Test Invoice")
        existing_line = models.InvoiceLine.objects.create(
            invoice=invoice,
            name="Existing Line",
            amount="10.00",
        )

        response = APIClient().patch(
            reverse("invoice-detail", kwargs={"pk": invoice.pk}),
            data={
                # Keep the existing line by including its pk.
                "invoice_lines[0]id": str(existing_line.pk),
                "invoice_lines[0]name": existing_line.name,
                "invoice_lines[0]amount": str(existing_line.amount),
                # Add a brand-new line with no pk.
                "invoice_lines[1]name": "New Line",
                "invoice_lines[1]amount": "20.00",
            },
            format="multipart",
        )

        assert response.status_code == 200
        assert models.InvoiceLine.objects.filter(invoice=invoice).count() == 2
