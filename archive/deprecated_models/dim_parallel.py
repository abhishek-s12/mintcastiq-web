from django.db import models
from django.db.models import DO_NOTHING

from .soft_delete_mixin import SoftDeleteMixin
from .base_identity import BaseIdentity
from .dim_set import DimSet

class DimParallel(SoftDeleteMixin):
    id = models.AutoField(primary_key=True)
    dim_set = models.ForeignKey(DimSet, on_delete=DO_NOTHING, null=False)
    name = models.CharField(max_length=50)        # canonical uppercase
    raw_name = models.CharField(max_length=50)    # vendor text
    print_run = models.IntegerField(blank=True, null=True)

    class Meta:
        db_table = "dim_parallel"
        constraints = [
            models.UniqueConstraint(
                fields=["dim_set", "name"],
                name="unique_parallel_name",
            )
        ]

    def __str__(self):
        return self.name


