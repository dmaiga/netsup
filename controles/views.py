from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from controles.forms import ControleSiteForm, build_pointage_formset
from controles.models import ControleSite
from controles.services import enregistrer_controle
from sites.models import Site
from users.permissions import superviseur_requis


@superviseur_requis
def controle_site(request, site_id):
    site = get_object_or_404(Site, id=site_id, superviseur=request.user)

    # Agents actuellement affectés à ce site (via AffectationAgent M2M)
    agents = site.get_agents_actifs()

    if request.method == "POST":
        form = ControleSiteForm(request.POST, request.FILES, site=site)
        pointage_formset = build_pointage_formset(agents, data=request.POST)

        ids_agents = {agent.id for agent in agents}
        pointage_valide = pointage_formset.is_valid() and all(
            f.cleaned_data.get("technicien_id") in ids_agents for f in pointage_formset
        )
        if not pointage_valide and pointage_formset.is_valid():
            messages.error(request, "Le pointage contient un technicien qui n'est pas affecté à ce site.")

        if form.is_valid() and pointage_valide:
            controle = enregistrer_controle(
                site=site,
                superviseur=request.user,
                form=form,
                pointages=[f.cleaned_data for f in pointage_formset],
                agents=agents,
                gps_lat=request.POST.get("gps_lat"),
                gps_long=request.POST.get("gps_long"),
            )
            nb_presents, nb_prevus = controle.techniciens_presents, controle.techniciens_prevus
            messages.success(
                request, f"Contrôle enregistré pour {site.nom} — {nb_presents} présent(s) sur {nb_prevus} prévu(s)."
            )
            return redirect("superviseur_sites")

    else:
        form = ControleSiteForm(site=site)
        pointage_formset = build_pointage_formset(agents)

    return render(
        request,
        "controle/form.html",
        {
            "form": form,
            "site": site,
            "agents": agents,
            "pointage_formset": pointage_formset,
        },
    )


@superviseur_requis
def controle_list(request):
    controles_list = ControleSite.objects.filter(superviseur=request.user)

    filtre = request.GET.get("filter")
    if filtre == "incidents":
        controles_list = controles_list.filter(incident=True)
    elif filtre == "semaine":
        une_semaine_ago = timezone.now() - timedelta(days=7)
        controles_list = controles_list.filter(date__gte=une_semaine_ago)

    controles_list = controles_list.order_by("-date")

    paginator = Paginator(controles_list, 10)
    page_number = request.GET.get("page")
    controles = paginator.get_page(page_number)

    return render(request, "controle/controle_list.html", {"controles": controles, "current_filter": filtre})


@superviseur_requis
def controle_detail(request, pk):
    controle = get_object_or_404(ControleSite, pk=pk, superviseur=request.user)
    pointages = controle.pointages.select_related("technicien").order_by("technicien__nom")

    return render(
        request,
        "controle/controle_detail.html",
        {
            "controle": controle,
            "pointages": pointages,
        },
    )


@superviseur_requis
def scan(request):
    return render(request, "controle/scan.html")


def scan_redirect(request, site_id):
    if not request.user.is_authenticated:
        return redirect_to_login(reverse("controle_site", kwargs={"site_id": site_id}))
    return redirect("controle_site", site_id=site_id)
