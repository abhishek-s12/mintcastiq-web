class FactSessions(SoftDeleteMixin):
    """
    Stores authenticated user session records.

    Tracks session tokens, associated users, creation times,
    and expiration timestamps used for session management
    and authentication.
    """

    session_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(DimUsers, on_delete=models.PROTECT, null=False)
    session_token = models.CharField(unique=True, max_length=255)
    expires_at = models.DateTimeField()
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'fact_sessions'