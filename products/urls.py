from django.urls import path

from . import views

app_name = "products"   # "sobrenome" das rotas deste app

urlpatterns = [
    path("", views.products_list, name="lista"),
    path("new_product", views.product_new, name="new"),
    path("<slug:slug>", views.product_page, name="page"),
]