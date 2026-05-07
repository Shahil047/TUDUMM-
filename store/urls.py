from django.urls import path
from .import views
urlpatterns = [
    path('',views.index,name='index'),
    path('index/',views.index,name='index'),
    path('', views.index, name='home'),
    path('login/', views.login, name='login'),
    path('profile/',views.profile,name='profile'),
    path('editprofile/',views.editprofile,name='editprofile'),
    path('home/',views.home,name='home'),
    path('register/',views.register,name='register'),
    path('product_list/', views.product_list, name='products'),
    path('cart/', views.cart, name='cart'),
    path('addtocart/',views.addtocart,name='addtocart'),
    path('cart/',views.cart,name='cart'),
    path('removefromcart/<int:index>/',views.removefromcart,name='removefromcart'),
    path('wishlist/',views.wishlist,name='wishlist'),
    path('addtowishlist/',views.addtowishlist,name='addtowishlist'),
    path('removefromwishlist/<int:index>/',views.removefromwishlist,name='removefromwishlist'),
    path('feedback/', views.feedback, name='feedback'),
]