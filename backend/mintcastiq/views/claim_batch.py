from django.db import transaction
import uuid

def claim_batch(request):
    if not request.user.is_moderator:
        return HttpResponseForbidden("Not authorized")

    with transaction.atomic():
        items = (
            FactCardValidation.objects
            .select_for_update(skip_locked=True)
            .filter(status="pending")
            .order_by("validation_id")[:10]
        )

        if not items:
            return redirect("moderator_view")

        batch_uuid = uuid.uuid4()

        for item in items:
            item.assign_to(request.user, batch_uuid)

    return redirect("moderator_view")
