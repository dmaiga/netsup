# users/views_superviseur.py
from django.shortcuts import get_object_or_404, redirect, render

from users.forms import TechnicienTerrainForm
from users.models import Technicien
from users.permissions import superviseur_requis


@superviseur_requis
def create_technicien(request):

    form = TechnicienTerrainForm(
        request.POST or None,
        request.FILES or None
    )

    if form.is_valid():

        technicien = form.save(commit=False)

        technicien.superviseur = request.user

        technicien.save()

        return redirect(
            'technicien_list'
        )

    context = {
        'form': form
    }

    return render(
        request,
        'users/superviseur/create_technicien.html',
        context
    )


@superviseur_requis
def technicien_list(request):

    techniciens = (
        Technicien.objects
        .filter(
            superviseur=request.user
        )
        .order_by('prenom', 'nom')
    )

    context = {
        'techniciens': techniciens
    }

    return render(
        request,
        'users/superviseur/technicien_list.html',
        context
    )


@superviseur_requis
def technicien_detail(request, pk):

    technicien = get_object_or_404(
        Technicien,
        pk=pk,
        superviseur=request.user
    )

    sites = technicien.get_sites_actifs()

    context = {
        'technicien': technicien,
        'sites': sites
    }

    return render(
        request,
        'users/superviseur/technicien_detail.html',
        context
    )