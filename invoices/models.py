from django.db import models

# Create your models here.
#invoice
class Invoice(models.Model):
    invoice_number = models.CharField(max_length=20)
    customer_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date_created = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return self.invoice_number