from django.shortcuts import render,redirect
from .forms import EmailLoginForm, inventory_reg
from django.contrib.auth import login,logout
from .models import Products,Sales,Suppliers

# Create your views here.
def categories(request):
    return render(request,"inventory/categories.html")


def dashboard(request):
    products = Products.objects.all()
    sales = Sales.objects.all()
    suppliers = Suppliers.objects.all()
    
    context = {'products':products, 'sales':sales,'suppliers':suppliers}
    return render(request,"inventory/dashboard.html",context)


def products(request):
    return render(request,"inventory/products.html")

def sales(request):
    return render(request,"inventory/sales.html")


def stocks(request):
    return render(request,"inventory/stocks.html")

def suppliers(request):
    return render(request,"inventory/suppliers.html")

def users(request):
    return render(request,"inventory/users.html")


def display_form(request):

    if request.method == "POST":
        form = inventory_reg(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = inventory_reg()

    return render(request, "inventory/register.html", {'form': form})

def login_view(request):

    form = EmailLoginForm()

    if request.method == 'POST':
        form = EmailLoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    return render(request, "inventory/login.html", {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')