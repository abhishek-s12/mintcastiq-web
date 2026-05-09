def moderator_action(request, validation_id):
    if not request.user.is_moderator:
        return HttpResponseForbidden("Not authorized")

    item = FactCardValidation.objects.get(pk=validation_id)

    action = request.POST.get("action")

    if action == "approve":
        item.approve()
    elif action == "reject":
        item.reject()
    elif action == "resubmit":
        item.resubmit()

    return redirect("moderator_view")
