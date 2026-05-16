# domain/models/dim_card.py
# domain/models/dim_card.py
from django.db import models
from .enums import SportEnum, LeagueEnum


class DimCard(models.Model):
    # Set-level metadata
    set_year = models.IntegerField(null=True, blank=True)
    publisher = models.CharField(max_length=50, null=True, blank=True)
    set_name = models.CharField(max_length=100, null=True, blank=True)

    # Domain classification
    sport = models.CharField(
        max_length=20,
        choices=SportEnum.choices,
        null=True,
        blank=True,
    )

    league = models.CharField(
        max_length=20,
        choices=LeagueEnum.choices,
        null=True,
        blank=True,
    )

    # Subset metadata
    subset_id = models.IntegerField(null=True, blank=True)
    subset_name = models.CharField(max_length=100, null=True, blank=True)

    # Card metadata
    card_number = models.CharField(max_length=20, null=True, blank=True)
    player = models.CharField(max_length=100, null=True, blank=True)
    team = models.CharField(max_length=100, null=True, blank=True)

    # Canonicalized fields (nullable until pipeline is stable)
    canonical_player = models.CharField(max_length=100, null=True, blank=True)
    canonical_team = models.CharField(max_length=100, null=True, blank=True)
    canonical_number = models.CharField(max_length=20, null=True, blank=True)

    # Metadata identity hash (not card identity)
    sha256 = models.CharField(max_length=64, unique=True)

    class Meta:
        db_table = "dim_card"
        indexes = [
            models.Index(fields=["sha256"]),
            models.Index(fields=["league", "sport"]),
        ]
