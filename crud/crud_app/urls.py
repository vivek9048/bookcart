from django.urls import path
from . import views
from .views import createBook

urlpatterns = [

     path('create-book',views.createBook,name='createbook'),
     path('',views.showBooks,name='showbooks'),

     path('details/<int:book_id>/',views.detailsBook,name='details'),

     path('update/<int:book_id>/',views.updateBook,name='update'),

     path('delete/<int:book_id>/',views.deleteBook,name='delete'),

     path('author/',views.Create_Author,name='author'),

     path('index/',views.index,name='index'),

     path('search/', views.Search_Book, name='search'),

     path('register/',views.Register_user,name='register'),

     path('login/',views.loginUser,name='login'),

     path('logout/',views.logOut,name='logout'),

    path('home/', views.HomePage, name='home'),









]