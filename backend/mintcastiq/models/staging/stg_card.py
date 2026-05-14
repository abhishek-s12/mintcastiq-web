from django.db import models
from mintcastiq.models.dim_set import DimSet
from django.utils import timezone
from mintcastiq.models.ref_team import Team

class StgCard(models.Model):
    id = models.AutoField(primary_key=True)
    set_year = models.IntegerField()
    publisher = models.CharField(max_length=64)
    set_name = models.CharField(max_length=128)
    sport = models.CharField(max_length=32)
    subset = models.ForeignKey(DimSet, on_delete=models.CASCADE, null=False)
    subset_name = models.CharField(max_length=128, blank=True, null=True)
    card_number = models.CharField(max_length=32, blank=True, null=True)
    player = models.CharField(max_length=128, blank=True, null=True)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, null=True)
    raw = models.CharField(max_length=256, blank=True, null=True)
    sha256 = models.BinaryField(editable=False)
    json_path = models.CharField(max_length=64)
    loaded_at = models.DateTimeField(default=timezone.now)

    identity_fields = (
        "subset_id",
        "card_number",
        "player",
        "team",
    )

    class Meta:
        db_table = "stg_card"
