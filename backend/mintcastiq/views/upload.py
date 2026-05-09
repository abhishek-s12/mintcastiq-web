from django.shortcuts import redirect
from django.views.decorators.http import require_POST
from mintcastiq.models.dim_card import DimCard
from mintcastiq.models.fact_card_validation import FactCardValidation

@require_POST
def upload_card_image(request):
    image = request.FILES.get("image")
    if not image:
        return redirect("dashboard")

    # Create a DimCard entry (empty metadata for now)
    card = DimCard.objects.create(
        image=image,
        # other fields null for now
    )

    # Create a validation record
    FactCardValidation.objects.create(card=card)

    return redirect("dashboard")
