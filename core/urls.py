from django.urls import path
from . import views
from .views import products_view
from .views import boys_products
from .views import  girls_view
from .views import  soap_list
from .views import  stroller_products
from .views import  bottle_view
from .views import  offers_view


from .views import payment_view 
from .views import success_view


urlpatterns = [
    path('', views.home, name='home'),
    path('products/', products_view, name='products'),
    path('boys/', boys_products, name='boys'),
    path('girls/', girls_view, name='girls'),
    path('soap/', soap_list, name='soap'),
    path('stroller/', stroller_products, name='stroller'),
    path('bottle/', bottle_view, name='bottle'),
    path('offers/', offers_view, name='offers'),
    
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('product/', views.product, name='product'),
    path('addtocard/', views.addtocard, name='addtocard'),
    path('payment/', views.payment, name='payment'),
    path('payment/', views.payment_view, name='payment'),

     path('success/', views.success_view, name='success'),

    path('search/', views.search_redirect, name='search_redirect'),
    path('register/', views.register, name='register'),

    

]