from django.db import models
from django.utils import timezone
from django.contrib.auth import get_user_model
import uuid

from .soft_delete_mixin import SoftDeleteMixin
from .dim_card import DimCard


class FactCardValidation(SoftDeleteMixin):
    
     """
    Tracks the validation workflow for card records.

    Manages validation status, reviewer assignments, batch
    processing information, and approval or rejection states
    used during card verification.
    """
    
    STATUS_PENDING = "pending"
    STATUS_ASSIGNED = "assigned"
    STATUS_APPROVED = "approved"
    STATUS_REJECTED = "rejected"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_ASSIGNED, "Assigned"),
        (STATUS_APPROVED, "Approved"),
        (STATUS_REJECTED, "Rejected"),
    ]

    validation_id = models.AutoField(primary_key=True)

    # The card being validated
    card = models.ForeignKey(
        DimCard,
        on_delete=models.DO_NOTHING,
        db_index=True,
        null=False,
        blank=False,
    )

    # State machine
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
        db_index=True,
    )

    # Batch assignment
    assigned_to = models.ForeignKey(
        get_user_model(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_validations",
        db_index=True,
    )

    assigned_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    batch_id = models.UUIDField(
        null=True,
        blank=True,
        default=None,
        db_index=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "fact_card_validation"
        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["assigned_to"]),
            models.Index(fields=["batch_id"]),
        ]

    # --- State transitions ---

    def assign_to(self, user, batch_uuid=None):
        self.status = self.STATUS_ASSIGNED
        self.assigned_to = user
        self.assigned_at = timezone.now()
        self.batch_id = batch_uuid or uuid.uuid4()
        self.save(update_fields=["status", "assigned_to", "assigned_at", "batch_id"])

    def approve(self):
        self.status = self.STATUS_APPROVED
        self.assigned_to = None
        self.assigned_at = None
        self.batch_id = None
        self.save(update_fields=["status", "assigned_to", "assigned_at", "batch_id"])

    def reject(self):
        self.status = self.STATUS_REJECTED
        self.assigned_to = None
        self.assigned_at = None
        self.batch_id = None
        self.save(update_fields=["status", "assigned_to", "assigned_at", "batch_id"])

    def resubmit(self):
        self.status = self.STATUS_PENDING
        self.assigned_to = None
        self.assigned_at = None
        self.batch_id = None
        self.save(update_fields=["status", "assigned_to", "assigned_at", "batch_id"])
