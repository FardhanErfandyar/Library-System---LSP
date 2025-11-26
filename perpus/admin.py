from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Peminjam, Buku, Peminjaman  
from .forms import CustomUserCreationForm, CustomUserChangeForm

class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = Peminjam
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ()}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('email', 'first_name', 'last_name')}),
    )

class BukuAdmin(admin.ModelAdmin):
    list_display = ('judul_buku', 'nama_pengarang', 'nama_penerbit', 'tgl_terbit')
    search_fields = ('judul_buku', 'nama_pengarang')
    list_filter = ('nama_penerbit', 'tgl_terbit')
    list_per_page = 20
    
class PeminjamanAdmin(admin.ModelAdmin):
    list_display = ('id_peminjam', 'id_buku', 'tgl_pesan', 'tgl_ambil', 'status_pinjam')
    search_fields = ('user', 'nama_pengarang')
    list_filter = ('status_pinjam', 'tgl_pesan', 'tgl_ambil')
    list_editable = ('status_pinjam',)
    list_per_page = 20

# Daftarkan
admin.site.register(Peminjaman, PeminjamanAdmin)
admin.site.register(Peminjam, CustomUserAdmin)
admin.site.register(Buku, BukuAdmin)