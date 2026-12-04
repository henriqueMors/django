from django.urls import path

from . import views

app_name = "products"   # "sobrenome" das rotas deste app

urlpatterns = [
    path("", views.products_list, name="lista"),
    path("new_product", views.new_product, name="new"),
    path("<slug:slug>", views.product_page, name="page"),
]