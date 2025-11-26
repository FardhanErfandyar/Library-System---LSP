from django.db import models
from django.contrib.auth.models import AbstractUser

class Peminjam(AbstractUser):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'first_name', 'last_name']

    def __str__(self):
        return f"{self.username} ({self.email}) last login at {self.last_login}"

    def __unicode__(self):
        return 
    
class Buku(models.Model):
    judul_buku = models.CharField(max_length=200)
    tgl_terbit = models.DateField()
    nama_pengarang = models.CharField(max_length=100)
    nama_penerbit = models.CharField(max_length=100)

    def __str__(self):
        return self.judul_buku

    def __unicode__(self):
        return 

class Peminjaman(models.Model):
    id_buku = models.ForeignKey(Buku, on_delete=models.CASCADE)
    id_peminjam = models.ForeignKey(Peminjam, on_delete=models.CASCADE)
    tgl_pesan = models.DateField(auto_now_add=True)
    tgl_ambil = models.DateField(null=True, blank=True)
    tgl_wajibkembali = models.DateField(null=True, blank=True)
    tgl_kembali = models.DateField(null=True, blank=True)
    STATUS_CHOICES = [
        ('diproses', 'Diproses'),
        ('disetujui', 'Disetujui'),
        ('ditolak', 'Ditolak'),
        ('selesai', 'Selesai'),
    ]
    status_pinjam = models.CharField(max_length=20, choices=STATUS_CHOICES, default='diproses')

    def __str__(self):
        return f"{self.id_peminjam.username} - {self.id_buku.judul_buku} ({self.status_pinjam})"

    def __unicode__(self):
        return 
