from django.db import models

class Mahasiswa(models.Model):
    nama = models.CharField(max_length=100)
    npm = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    nohp = models.CharField(max_length=15)
    alamat = models.CharField(max_length=255, default='-')
    jurusan = models.CharField(max_length=100)

    def __str__(self):
        return self.nama
