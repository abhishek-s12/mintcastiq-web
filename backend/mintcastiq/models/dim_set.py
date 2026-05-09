# domain/models/dim_set.py
from django.db import models
from .base_identity import BaseIdentity


class DimSet(BaseIdentity):
    """
    Canonical set/subset identity.
    Identity is computed in PostgreSQL via trigger → sha256 BYTEA.
    BaseIdentity fields 'checksum' and 'status' are disabled.
    """

    # Disable BaseIdentity hashing + lifecycle
    checksum = None
    status = None

    # DB-driven identity
    sha256 = models.BinaryField(unique=True, editable=False)

    # Identity fields for BaseIdentity (still used for friendly_name, immutability)
    identity_fields = (
        "set_year",
        "publisher",
        "set_name",
        "subset_name",
        "sport",
    )

    friendly_name_template = "{set_year} {publisher} {set_name} - {subset_name}"

    # Actual fields
    set_year = models.IntegerField()
    publisher = models.CharField(max_length=64)
    set_name = models.CharField(max_length=128)
    subset_name = models.CharField(max_length=128, blank=True, null=True)
    sport = models.CharField(max_length=32)
    raw_name = models.CharField(max_length=128, default="unknown")
    updated_at = models.DateTimeField(blank=True, null=True)
    class Meta:
        db_table = "dim_set"

    def __str__(self):
        return self.friendly_name
