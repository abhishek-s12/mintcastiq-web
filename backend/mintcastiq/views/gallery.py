import os
from django.conf import settings
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage

UPLOAD_DIR = os.path.join(settings.MEDIA_ROOT, "cards")

def gallery(request):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    error = None

    if request.method == "POST":
        files = request.FILES.getlist("images")

        if not files:
            error = "Please select at least one image."
        elif len(files) > 12:
            error = "You can upload up to 12 images at a time."
        else:
            fs = FileSystemStorage(location=UPLOAD_DIR)
            for f in files:
                fs.save(f.name, f)

    images = sorted(os.listdir(UPLOAD_DIR))

    return render(request, "gallery/index.html", {
        "images": images,
        "error": error,
    })
