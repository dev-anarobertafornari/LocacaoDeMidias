from django.urls import path
from . import views

urlpatterns = [
    path('', views.listagem_midias, name='listagem_midias'),
    path('criar/', views.criar_midias, name='criar_midias'),
    path('atualizar/<int:pk>/', views.atualizar_midias, name='atualizar_midias'),
    path('excluir/<int:pk>/', views.excluir_midias, name='excluir_midias'),
]

