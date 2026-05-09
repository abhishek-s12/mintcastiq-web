from django.shortcuts import render, redirect
from django.http import HttpResponseForbidden
from mintcastiq.models.fact_card_validation import FactCardValidation

def moderator_view(request):
    if not request.user.is_moderator:
        return HttpResponseForbidden("Not authorized")

    # Find an assigned card
    item = FactCardValidation.objects.filter(
        assigned_to=request.user,
        status="assigned"
    ).order_by("validation_id").first()

    if not item:
        return render(request, "moderator_no_batch.html")

    return render(request, "moderator.html", {"item": item})
