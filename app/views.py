from django.shortcuts import render, redirect, get_object_or_404
from app.forms import UserRegisterForm
from django.contrib.auth import login as auth_login # Renomeado para evitar conflito com a view login
from django.contrib.auth.decorators import login_required
from .models import Produto, CarrinhoItem # Adicionado CarrinhoItem

def home(request):
    lista_produtos = Produto.objects.all()
    return render(request, 'pages/home.html', {'produtos': lista_produtos})

def login(request):
    return render(request, 'registration/login.html')

def registering(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST) 
        if form.is_valid():
            user = form.save()
            auth_login(request, user) # Correção na forma de logar o usuário
            return redirect('home')
        else:
            print(form.errors)  
    else:
        form = UserRegisterForm()
    return render(request, 'registration/registering.html', {'form': form})

def product_detail(request, id):
    produto = get_object_or_404(Produto, id=id)
    return render(request, 'pages/product_detail.html', {'product': produto})

def cardapio(request):
    lista_produtos = Produto.objects.all()
    return render(request, 'pages/cardapio.html', {'produtos': lista_produtos})

# --- NOVA FUNÇÃO PARA ADICIONAR NO BANCO ---
@login_required
def adicionar_ao_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    
    # Busca se o item já existe no carrinho deste usuário
    item, created = CarrinhoItem.objects.get_or_create(
        usuario=request.user, 
        produto=produto
    )
    
    if not created:
        item.quantidade += 1
        item.save()
        
    return redirect('profile_page')

# --- PROFILE PAGE ATUALIZADA (USANDO O MODEL) ---
@login_required
def profile_page(request):
    # 1. Recuperar itens do banco de dados vinculados ao usuário logado
    itens_db = CarrinhoItem.objects.filter(usuario=request.user).select_related('produto')
    
    itens_carrinho = []
    total_carrinho = 0
    ids_no_carrinho = []

    # 2. Processar itens para o formato que o template espera
    for item in itens_db:
        subtotal = item.produto.preco * item.quantidade
        total_carrinho += subtotal
        ids_no_carrinho.append(item.produto.id)

        itens_carrinho.append({
            'produto': item.produto,
            'quantidade': item.quantidade,
            'preco_unitario': item.produto.preco,
            'subtotal': subtotal,
            'id_banco': item.id # Caso precise para deletar
        })

    # 3. Lógica de Sugestões (Exclui o que já está no carrinho do banco)
    total_produtos_db = Produto.objects.count()
    quantidade_sugestoes = max(1, total_produtos_db // 2)
    sugestoes = Produto.objects.exclude(id__in=ids_no_carrinho).order_by('?')[:quantidade_sugestoes]

    context = {
        'carrinho': itens_carrinho,
        'total_carrinho': total_carrinho,
        'sugestoes': sugestoes,
    }

    return render(request, 'pages/profile.html', context)