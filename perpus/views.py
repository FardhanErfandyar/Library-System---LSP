from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .forms import LoginForm, RegisterForm
from .models import Buku, Peminjaman, Peminjam
from django.utils import timezone 

def landing_page(request):
    return render(request, 'landing.html')

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('daftar_pemesanan')  
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'pendaftaran.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "Anda telah berhasil logout.")
    return redirect('login')

@login_required
def pendataan_peminjaman(request, book_id):  
    buku_yang_dipinjam = get_object_or_404(Buku, id=book_id)
    if request.method == 'POST':
        Peminjaman.objects.create(
            id_buku=buku_yang_dipinjam,
            id_peminjam=request.user,
            status_pinjam='diproses'
        )
        
        messages.success(request, f"Berhasil meminjam '{buku_yang_dipinjam.judul_buku}'. Tunggu persetujuan admin.")
        return redirect('daftar_pemesanan')

    return render(request, 'pendataan_peminjaman.html', {'buku': buku_yang_dipinjam})

@login_required
def daftar_pemesanan(request):
    riwayat_pinjam = Peminjaman.objects.filter(id_peminjam=request.user).order_by('-id')
    
    context = {
        'riwayat': riwayat_pinjam
    }
    return render(request, 'daftar_pemesanan.html', context)


def daftar_buku(request):
    semua_buku = Buku.objects.all().order_by('-id') 
    context = {
        'books': semua_buku
    }
    return render(request, 'daftar_buku.html', context)  

@user_passes_test(lambda u: u.is_superuser) 
def manajemen_peminjaman(request):
    loans = Peminjaman.objects.all().order_by('-id')
    return render(request, 'manajemen_peminjaman.html', {'loans': loans})

@user_passes_test(lambda u: u.is_superuser)
def update_status_peminjaman(request, loan_id, status_baru):
    pinjaman = get_object_or_404(Peminjaman, id=loan_id)
    
    pinjaman.status_pinjam = status_baru
    hari_ini = timezone.now().date()
    
    if status_baru == 'disetujui':
        pinjaman.tgl_ambil = hari_ini
    elif status_baru == 'selesai':
        pinjaman.tgl_kembali = hari_ini
        
    pinjaman.save()
    
    messages.success(request, f"Status peminjam {pinjaman.id_peminjam.username} diubah jadi {status_baru}.")
    return redirect('manajemen_peminjaman')

@user_passes_test(lambda u: u.is_superuser)
def hapus_peminjaman(request, loan_id):
    pinjaman = get_object_or_404(Peminjaman, id=loan_id)
    pinjaman.delete()
    messages.warning(request, "Data peminjaman berhasil dihapus.")
    return redirect('manajemen_peminjaman')

@user_passes_test(lambda u: u.is_superuser)
def manajemen_user(request):
    users = Peminjam.objects.all().order_by('-date_joined')
    return render(request, 'manajemen_user.html', {'users': users})

@user_passes_test(lambda u: u.is_superuser)
def toggle_user_status(request, user_id, action):
    user_target = get_object_or_404(Peminjam, id=user_id)
    
    if user_target == request.user:
        messages.error(request, "Anda tidak bisa mengubah status akun Anda sendiri.")
        return redirect('manajemen_user')

    if action == 'activate':
        user_target.is_active = True
        msg = f"User {user_target.username} berhasil diaktifkan."
    elif action == 'deactivate':
        user_target.is_active = False
        msg = f"User {user_target.username} berhasil dinonaktifkan (Ban)."
    elif action == 'make_staff':
        user_target.is_staff = True
        msg = f"User {user_target.username} diangkat menjadi Staff."
    elif action == 'remove_staff':
        user_target.is_staff = False
        msg = f"User {user_target.username} diturunkan menjadi Member biasa."
    
    user_target.save()
    messages.success(request, msg)
    return redirect('manajemen_user')

@user_passes_test(lambda u: u.is_superuser)
def hapus_user(request, user_id):
    user_target = get_object_or_404(Peminjam, id=user_id)
    
    if user_target == request.user:
        messages.error(request, "Dilarang menghapus akun sendiri!")
        return redirect('manajemen_user')
        
    username = user_target.username
    user_target.delete()
    messages.warning(request, f"User {username} telah dihapus permanen.")
    return redirect('manajemen_user')