from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def HomePageView(request):
    return HttpResponse("Welcome to the Home Page!")

# class HomePageView(TemplateView):
    template_name = 'invoices/home.html'



def show_search(request):
    search_query = request.GET.get('search', '')
    return HttpResponse(f"Showing invoices. Search query: {search_query}") 

def show_invoices(request):
    data ={
        'customer_name': 'John Doe',
        'invoice_number': 'INV-001',
        'amount': 100.00,
    }
    return render(request, 'invoies_list.html', data)


def invoice_detail(request):
    data = {
        'all_invoices': [
            {'invoice_number': 'INV-001', 'customer_name': 'John Doe', 'amount': 100.00},
            {'invoice_number': 'INV-002', 'customer_name': 'Jane Smith', 'amount': 200.00},
            {'invoice_number': 'INV-003', 'customer_name': 'Bob Johnson', 'amount': 7050.00},
        ]
    }
    return render(request, 'invoices_details.html', data)