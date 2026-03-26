from django.urls import path
from . import views

urlpatterns = [
    path('', views.locacao_listagem, name='locacao_listagem'),
    path('nova/', views.locacao_criar, name='locacao_criar'),
    path('<int:pk>/cancelar/', views.locacao_cancelar, name='locacao_cancelar'),
    # ...
]