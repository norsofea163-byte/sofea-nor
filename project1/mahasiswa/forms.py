from django import forms
from .models import Mahasiswa

class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['nama', 'npm', 'email', 'nohp', 'alamat', 'jurusan']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan nama'}),
            'npm': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan NPM'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan email'}),
            'nohp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masukkan No HP'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Masukkan alamat'}),
            'jurusan': forms.Select(attrs={'class': 'form-select'}, choices=[
                ('','Pilih Jurusan'),
                ('Teknik Informatika','Teknik Informatika'),
                ('Sistem Informasi','Sistem Informasi'),
                ('Teknik Komputer','Teknik Komputer'),
                ('Manajemen Informatika','Manajemen Informatika'),
            ]),
        }