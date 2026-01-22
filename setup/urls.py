from django.urls import path, include
from app.views import home, login, registering, product_detail, cardapio, profile_page, adicionar_ao_carrinho

urlpatterns = [
    path('', home, name='home'),
    
    # Rotas de Autenticação
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/login/', login, name='login'),
    path('accounts/registering/', registering, name='registering'),
    
    # CORREÇÃO AQUI: Adicionamos <int:id> para saber QUAL produto mostrar
    # E mudamos de 'product/' para 'produto/' para bater com o link do HTML
    path('product/<int:id>/', product_detail, name='product_detail'),
    path('cardapio/', cardapio, name='cardapio'),
    path('profile/', profile_page, name='profile_page'),
    path('adicionar-ao-carrinho/<int:produto_id>/', adicionar_ao_carrinho, name='adicionar_ao_carrinho'),
]