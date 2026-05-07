from django.shortcuts import render

def dashboard(request):
    is_moderator = getattr(request.user, "is_moderator", False)
    return render(request, "dashboard.html", {
        "is_moderator": is_moderator,
    })
