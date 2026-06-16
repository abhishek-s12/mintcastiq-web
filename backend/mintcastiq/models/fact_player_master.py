from django.db import models
from .dim_card import DimCard
from .ref_parallel import RefParallel
from .base_identity import BaseIdentity
from .soft_delete_mixin import SoftDeleteMixin

class FactPlayerMaster(SoftDeleteMixin):
    """
    Represents a master record for player-card associations.

    Stores standardized player information and links it
    to specific card and parallel records for consistent
    player identification and data management.
    """

    id = models.AutoField(primary_key=True)

    full_name = models.CharField(max_length=128)
    player_name = models.CharField(max_length=64)

    card = models.ForeignKey(DimCard, on_delete=models.PROTECT, null=False)
    parallel = models.ForeignKey(RefParallel, on_delete=models.PROTECT, null=False)

    class Meta:
        db_table = 'fact_player_master'