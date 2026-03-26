from django.urls import path
from . import views

urlpatterns = [
    path('', views.listagem_atores, name='listagem_atores'),
    path('novo/', views.criar_atores, name='criar_atores'),
    path('<int:ator_id>/editar/', views.atualizar_atores, name='atualizar_atores'),
    path('<int:ator_id>/excluir/', views.excluir_atores, name='excluir_atores'),
]
