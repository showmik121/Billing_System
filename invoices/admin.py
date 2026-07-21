from django.contrib import admin

from invoices.models import Invoice

# Register your models here.

class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'customer_name', 'amount', 'date_created', 'is_paid')
    list_filter = ('is_paid', 'date_created')
    search_fields = ('invoice_number', 'customer_name')
    ordering = ('-date_created',)

admin.site.register(Invoice,InvoiceAdmin)