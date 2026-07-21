from django.shortcuts import render,redirect

from django.http import HttpResponse

from .models import Invoice
from .forms import InvoiceForm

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



# মূলত এই ভিউটি আপনার অল ইনভয়েস ও ফিল্টারড ইনভয়েস দুটোই হ্যান্ডেল করতে পারে

def invoice_detail(request):

    all_invoices = Invoice.objects.all() # ডাটাবেজ থেকে সব ইনভয়েস আনা

    filtered_invoices = Invoice.objects.filter(is_paid=False) # শুধুমাত্র আনপেইডগুলো আনা

   

    data = {

        'all_invoices': all_invoices,

        'filtered_invoices': filtered_invoices

    }

    return render(request, 'invoices_details.html', data)



def create_invoice(request):

    # ১. ডাটাবেজে নতুন ইনভয়েস তৈরি করা

    Invoice.objects.create(

        invoice_number='INV-004',

        customer_name='Alice Brown',

        amount=150.00,

        is_paid=False

    )

   

    # ২. ডাটাবেজ থেকে সব ফ্রেশ ডেটা তুলে আনা

    all_invoices = Invoice.objects.all()

    filtered_invoices = Invoice.objects.filter(is_paid=False)

   

    # ৩. ডেটা ডিকশনারিতে প্যাক করে টেমপ্লেটে পাঠানো

    context = {

        'all_invoices': all_invoices,

        'filtered_invoices': filtered_invoices

    }

   

    return render(request, 'invoices_details.html', context)



def show_one_invoice(request):

    try:

        invoice = Invoice.objects.get(invoice_number='INV-004')

        return render(request, 'invoices_details.html', {'invoice': invoice})

    except Invoice.DoesNotExist:

        return HttpResponse("Invoice not found.")

   

def show_filtered_invoices(request):

    filtered_invoices = Invoice.objects.filter(is_paid=False)

    data = {

        'filtered_invoices': filtered_invoices

    }

    return render(request, 'invoices_details.html', data)



def update_invoice(request):

    # ইনভয়েস আপডেট করা

    Invoice.objects.filter(invoice_number='INV-004').update(is_paid=True)

   

    # আপডেটের পর রিফ্রেশড ডাটা পাঠানো

    all_invoices = Invoice.objects.all()

    filtered_invoices = Invoice.objects.filter(is_paid=False)

   

    data = {

        'all_invoices': all_invoices,

        'filtered_invoices': filtered_invoices,

    }

    return render(request, 'invoices_details.html', data)


#forms view
def create_invoice_with_form(request):

    if request.method == 'POST':

        form = InvoiceForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('detail')  # Redirect to the invoice list view after saving

    else:

        form = InvoiceForm()

   

    data = {

        'form': form

    }
    return render(request, 'create_invoice.html', data)