from django.shortcuts import render, redirect, get_object_or_404
from app.forms import UserRegisterForm
from django.contrib.auth import login
from .models import Produto

def home(request):
    lista_produtos = Produto.objects.all()
    return render(request, 'pages/home.html', {'produtos': lista_produtos})

def login(request):
    return render(request, 'registration/login.html')

def registering(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST) 
                
        if form.is_valid():
            form.save()
            login = (request, form)

            return redirect('home')
        else:
            print(form.errors)  # debug
            
    else:
        form = UserRegisterForm()
        
    return render(request, 'registration/registering.html', {'form': form})

def product_detail(request, id):
    produto = get_object_or_404(Produto, id=id)

    return render(request, 'pages/product_detail.html', {'product': produto})

def cardapio(request):
    lista_produtos = Produto.objects.all()
    
    return render(request, 'pages/cardapio.html', {'produtos': lista_produtos})