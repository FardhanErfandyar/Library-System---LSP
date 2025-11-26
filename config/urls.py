
from django.contrib import admin
from django.urls import path
from perpus import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('', views.landing_page, name='landing'),
    path('pendataan-peminjaman/<int:book_id>/', views.pendataan_peminjaman, name='pendataan_peminjaman'),
    path('daftar-pemesanan/', views.daftar_pemesanan, name='daftar_pemesanan'),
    path('daftar-buku/', views.daftar_buku, name='daftar_buku'),
    
    path('manajemen-peminjaman/', views.manajemen_peminjaman, name='manajemen_peminjaman'),
    path('update-status/<int:loan_id>/<str:status_baru>/', views.update_status_peminjaman, name='update_status'),
    path('hapus-peminjaman/<int:loan_id>/', views.hapus_peminjaman, name='hapus_peminjaman'),
    
    path('manajemen-user/', views.manajemen_user, name='manajemen_user'),
    path('user-action/<int:user_id>/<str:action>/', views.toggle_user_status, name='toggle_user_status'),
    path('hapus-user/<int:user_id>/', views.hapus_user, name='hapus_user'),
]



