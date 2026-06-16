from django.db import models
from .dim_card import DimCard
from .ref_parallel import RefParallel
from .soft_delete_mixin import SoftDeleteMixin
from .base_identity import BaseIdentity

class FactTeamMaster(SoftDeleteMixin):
    """
    Represents a master record linking teams to card variations.

    Stores team information and associates it with specific
    card and parallel records to support standardized team
    data management and lookups.
    """

    id = models.AutoField(primary_key=True)

    full_name = models.CharField(max_length=128)
    team_name = models.CharField(max_length=64)

    card = models.ForeignKey(DimCard, on_delete=models.PROTECT, null=False)
    parallel = models.ForeignKey(RefParallel, on_delete=models.PROTECT, null=False)

    class Meta:
        db_table = 'fact_team_master'