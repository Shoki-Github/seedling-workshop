import random

from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .forms import FundraiserForm, PledgeForm
from .models import Fundraiser, Payment, Pledge


def home(request):
    fundraisers = Fundraiser.objects.order_by("-created")
    return render(request, "fundraisers/home.html", {"fundraisers": fundraisers})


@login_required
def manage(request):
    fundraisers = Fundraiser.objects.order_by("-created")
    return render(
        request,
        "fundraisers/manage.html",
        {"fundraisers": fundraisers},
    )


@login_required
def fundraiser_create(request):
    if request.method == "POST":
        form = FundraiserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("manage")
    else:
        form = FundraiserForm()
    return render(request, "fundraisers/fundraiser_form.html", {"form": form})


def fundraiser_detail(request, fundraiser_id):
    fundraiser = get_object_or_404(Fundraiser, id=fundraiser_id)
    pledges = fundraiser.pledges.order_by("name")
    return render(
        request,
        "fundraisers/fundraiser_detail.html",
        {"fundraiser": fundraiser, "pledges": pledges},
    )


def pledge_create(request, fundraiser_id):
    fundraiser = get_object_or_404(Fundraiser, id=fundraiser_id)
    if request.method == "POST":
        form = PledgeForm(request.POST)
        if form.is_valid():
            pledge = form.save(commit=False)
            pledge.fundraiser = fundraiser
            pledge.save()
            return redirect("fundraiser_detail", fundraiser_id=fundraiser.id)
    else:
        form = PledgeForm()
    return render(
        request,
        "fundraisers/pledge_form.html",
        {"fundraiser": fundraiser, "form": form},
    )


def lipa(request, pledge_id):
    pledge = get_object_or_404(Pledge, id=pledge_id)
    return render(request, "fundraisers/lipa.html", {"pledge": pledge})


@require_POST
def payment_callback(request, pledge_id):
    pledge = get_object_or_404(Pledge, id=pledge_id)
    amount = pledge.balance()
    if amount <= 0:
        return redirect("fundraiser_detail", fundraiser_id=pledge.fundraiser_id)

    reference = f"DEMO-{random.getrandbits(60):015X}"
    while Payment.objects.filter(reference=reference).exists():
        reference = f"DEMO-{random.getrandbits(60):015X}"

    Payment.objects.create(pledge=pledge, amount=amount, reference=reference)
    return render(
        request,
        "fundraisers/payment_success.html",
        {"pledge": pledge, "reference": reference},
    )
