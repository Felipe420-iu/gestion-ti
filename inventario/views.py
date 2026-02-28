from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Equipo
from .forms import EquipoForm


def lista_equipos(request):
    equipos = Equipo.objects.all()

    # Dashboard stats
    total = equipos.count()
    total_pc = equipos.filter(tipo='PC').count()
    total_portatil = equipos.filter(tipo='PORTATIL').count()
    total_impresora = equipos.filter(tipo='IMPRESORA').count()

    context = {
        'equipos': equipos,
        'total': total,
        'total_pc': total_pc,
        'total_portatil': total_portatil,
        'total_impresora': total_impresora,
    }
    return render(request, 'inventario/lista_equipos.html', context)


def crear_equipo(request):
    if request.method == 'POST':
        form = EquipoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipo registrado exitosamente.')
            return redirect('lista_equipos')
    else:
        form = EquipoForm()

    return render(request, 'inventario/crear_equipo.html', {'form': form})


def editar_equipo(request, pk):
    equipo = get_object_or_404(Equipo, pk=pk)
    if request.method == 'POST':
        form = EquipoForm(request.POST, instance=equipo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipo actualizado exitosamente.')
            return redirect('lista_equipos')
    else:
        form = EquipoForm(instance=equipo)

    return render(request, 'inventario/crear_equipo.html', {'form': form, 'equipo': equipo})


def eliminar_equipo(request, pk):
    equipo = get_object_or_404(Equipo, pk=pk)
    if request.method == 'POST':
        equipo.delete()
        messages.success(request, 'Equipo eliminado correctamente.')
        return redirect('lista_equipos')

    return render(request, 'inventario/confirmar_eliminar.html', {'equipo': equipo})
