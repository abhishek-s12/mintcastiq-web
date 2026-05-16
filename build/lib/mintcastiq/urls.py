from django.contrib import admin
from django.urls import path, include
from rest_framework import routers

from mintcastiq.views.ping import ping
from mintcastiq.views.gallery import gallery
from mintcastiq.views.dashboard import dashboard
from mintcastiq.views.upload import upload_card_image
from mintcastiq.views.moderator import moderator_view
from mintcastiq.views.claim_batch import claim_batch
from mintcastiq.views.moderator_action import moderator_action

router = routers.DefaultRouter()

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include(router.urls)),

    path("ping/", ping),
    path("gallery/", gallery),

    # Dashboard
    path("dashboard/", dashboard),
    path("dashboard/upload/", upload_card_image, name="upload_card_image"),

    # Moderator
    path("dashboard/moderator/", moderator_view),
    path("dashboard/moderator/claim/", claim_batch),
    path("dashboard/moderator/action/<int:validation_id>/", moderator_action),
]
