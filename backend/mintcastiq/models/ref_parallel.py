from django.db import models
from django.db.models import DO_NOTHING

from .soft_delete_mixin import SoftDeleteMixin
from .dim_set import DimSet

class RefParallel(SoftDeleteMixin):
    """
    Represents a parallel variant within a card set.

    Stores canonical and source-specific parallel names,
    associated set information, and optional print run
    metadata used for card classification.
    """

    id = models.AutoField(primary_key=True)
    dim_set = models.ForeignKey(DimSet, on_delete=DO_NOTHING, null=False)
    name = models.CharField(max_length=50)        # canonical uppercase
    raw_name = models.CharField(max_length=50)    # vendor text
    print_run = models.IntegerField(blank=True, null=True)

    class Meta:
        db_table = "ref_parallel"
        constraints = [
            models.UniqueConstraint(
                fields=["dim_set", "name"],
                name="unique_parallel_name",
            )
        ]

    def __str__(self):
        return self.name