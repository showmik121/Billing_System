from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.template.loader import render_to_string
from io import BytesIO

try:
    from xhtml2pdf import pisa
except ImportError:  # pragma: no cover - optional dependency in local dev
    pisa = None

from .models import Invoice
from .forms import InvoiceForm
from django.db.models import Sum,Count,Q
from django.utils import timezone
from django.contrib.auth.decorators import login_required

def HomePageView(request):
    return render(request, 'home.html')


def show_search(request):
    search_query = request.GET.get('search', '')
    return HttpResponse(f"Showing invoices. Search query: {search_query}")


def show_invoices(request):
    data = {
        'customer_name': 'John Doe',
        'invoice_number': 'INV-001',
        'amount': 100.00,
    }
    return render(request, 'invoies_list.html', data)


def invoice_detail(request):
    all_invoices = Invoice.objects.all()
    filtered_invoices = Invoice.objects.filter(is_paid=False)
    data = {
        'all_invoices': all_invoices,
        'filtered_invoices': filtered_invoices,
    }
    return render(request, 'invoices_details.html', data)


def create_invoice(request):
    Invoice.objects.create(
        invoice_number='INV-004',
        customer_name='Alice Brown',
        amount=150.00,
        is_paid=False,
    )

    all_invoices = Invoice.objects.all()
    filtered_invoices = Invoice.objects.filter(is_paid=False)
    context = {
        'all_invoices': all_invoices,
        'filtered_invoices': filtered_invoices,
    }
    return render(request, 'invoices_details.html', context)


def show_one_invoice(request):
    try:
        invoice = Invoice.objects.get(invoice_number='INV-004')
        return render(request, 'invoices_details.html', {'invoice': invoice})
    except Invoice.DoesNotExist:
        return HttpResponse('Invoice not found.')


def show_filtered_invoices(request):
    filtered_invoices = Invoice.objects.filter(is_paid=False)
    data = {
        'filtered_invoices': filtered_invoices,
    }
    return render(request, 'invoices_details.html', data)


def update_invoice(request):
    Invoice.objects.filter(invoice_number='INV-004').update(is_paid=True)

    all_invoices = Invoice.objects.all()
    filtered_invoices = Invoice.objects.filter(is_paid=False)
    data = {
        'all_invoices': all_invoices,
        'filtered_invoices': filtered_invoices,
    }
    return render(request, 'invoices_details.html', data)


def create_invoice_with_form(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('detail')
    else:
        form = InvoiceForm()

    data = {
        'form': form,
    }
    return render(request, 'create_invoice.html', data)


#pdf generation
def generate_invoice_pdf(request, invoice_number):
    invoice = get_object_or_404(Invoice, invoice_number=invoice_number)

    if pisa is None:
        return HttpResponse("PDF generation is unavailable because xhtml2pdf is not installed.", status=500)

    # HTML রেন্ডার করুন
    html_string = render_to_string('invoice_pdf.html', {'invoice': invoice})

    # PDF তৈরি করুন (In-memory buffer)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html_string.encode("UTF-8")), result)

    if not pdf.err:
        response = HttpResponse(result.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'inline; filename="invoice_{invoice_number}.pdf"'
        return response

    return HttpResponse("PDF তৈরি করতে সমস্যা হয়েছে", status=500)


@login_required
def dashboard_view(request):
    now = timezone.now()
    
    metrics = Invoice.objects.aggregate(
        total_invoices=Count('id'),
        total_revenue=Sum('amount', filter=Q(is_paid=True)),
        pending_amount=Sum('amount', filter=Q(is_paid=False)),
        revenue_this_month=Sum(
            'amount', 
            filter=Q(is_paid=True, date_created__month=now.month, date_created__year=now.year)
        ),
        pending_count=Count('id', filter=Q(is_paid=False)),
        # 👇 এই লাইনটি যুক্ত করুন (যদি dueDate বা নির্দিষ্ট কোনো মেয়াদ না থাকে, তবে পেনْدিং সংখ্যাটিই দিতে পারেন অথবা ফিল্টার করতে পারেন)
        overdue_count=Count('id', filter=Q(is_paid=False)) 
    )

    recent_invoices = Invoice.objects.order_by('-date_created')[:5]

    context = {
        'metrics': metrics,
        'recent_invoices': recent_invoices,
    }
    return render(request, 'dashbord.html', context)