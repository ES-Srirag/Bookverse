from django.urls import path
from BookApp import views

urlpatterns = [

    path('index_page/', views.index_page, name='index_page'),
    path('', views.login_page, name='login_page'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('add_category/', views.add_category, name='add_category'),
    path('save_category/', views.save_category, name='save_category'),
    path('view_category/', views.view_category, name='view_category'),
    path('edit_category/<int:category_id>/', views.edit_category, name='edit_category'),
    path('update_category/<int:category_id>/', views.update_category, name='update_category'),
    path('delete_category/<int:category_id>/', views.delete_category, name='delete_category'),

    path('add_book/', views.add_book, name='add_book'),
    path('save_book/', views.save_book, name='save_book'),
    path('view_books/', views.view_books, name='view_books'),
    path('edit_book/<int:book_id>/', views.edit_book, name='edit_book'),
    path('update_book/<int:book_id>/', views.update_book, name='update_book'),
    path('delete_book/<int:book_id>/', views.delete_book, name='delete_book'),

    path('view_messages/', views.view_messages, name='view_messages'),
    path('go_to_customer_home/', views.go_to_customer_home, name='go_to_customer_home'),
]