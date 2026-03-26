from django.urls import path 
from . import views

urlpatterns = [
    path('', views.listagem_exemplar, name='listagem_exemplar'),
    path('novo/', views.criar_exemplar, name='criar_exemplar'),
    path('novos/multiplos/', views.criar_varios, name='criar_varios'),
    path('<int:pk>/editar/', views.atualizar_exemplar, name='atualizar_exemplar'), 
    path('<int:pk>/excluir/', views.excluir_exemplar, name='excluir_exemplar'),
]