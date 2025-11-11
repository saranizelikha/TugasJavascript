from django.shortcuts import render
from .forms import MahasiswaForm
from .models import Mahasiswa
def input_mahasiswa(request):
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            Mahasiswa.objects.create(
                nama=form.cleaned_data['nama'],
                npm=form.cleaned_data['npm'],
                email=form.cleaned_data['email']
            )
            pesan = "Data berhasil tersimpan"
            form = MahasiswaForm()  # reset form setelah submit
    else:
        form = MahasiswaForm()
    semua_mahasiswa = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/input.html', {
    'form': form,
        'pesan': pesan,
        'semua_mahasiswa': semua_mahasiswa
    })
