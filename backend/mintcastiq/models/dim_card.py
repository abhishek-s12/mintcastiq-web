# domain/models/dim_card.py
from django.db import models
from .base_identity import BaseIdentity
from .dim_set import DimSet
from .ref_team import Team


class DimCard(BaseIdentity):
    """
    Canonical card identity.
    Identity is computed in Python/CLI → checksum (hex SHA-256).
    """

    identity_fields = (
        "dim_set_id",
        "card_number",
        "player_name",
        "team_name",
    )

    friendly_name_template = "{dim_set.friendly_name} #{card_number} - {player_name}"

    dim_set = models.ForeignKey(DimSet, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True)

    card_number = models.CharField(max_length=32)
    player_name = models.CharField(max_length=128)
    team_name = models.CharField(max_length=128)

    class Meta:
        db_table = "dim_card"
        constraints = [
            models.UniqueConstraint(fields=["checksum"], name="uq_dim_card_checksum"),
        ]

