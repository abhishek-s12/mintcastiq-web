# domain/models/dim_card.py
from django.db import models
from django.utils import timezone
from .dim_set import DimSet
from .ref_team import Team


class DimCard(models.Model):

    identity_fields = (
        "subset_id",
        "card_number",
        "player",
        "team",
    )

    id = models.AutoField(primary_key=True)
    subset = models.ForeignKey(DimSet, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, null=True)
    card_number = models.CharField(max_length=32)
    player = models.CharField(max_length=128)
    sha256 = models.BinaryField(unique=True, editable=False)
    updated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "dim_card"


