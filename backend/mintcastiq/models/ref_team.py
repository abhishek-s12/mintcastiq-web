# domain/models/team.py
from django.db import models


class Team(models.Model):
    sport = models.CharField(max_length=32)
    name = models.CharField(max_length=128)   # Canonical team name
    city = models.CharField(max_length=128, blank=True, null=True)
    mascot = models.CharField(max_length=64, blank=True, null=True)

    class Meta:
        db_table = "ref_team"
        unique_together = ("sport", "name")

    def __str__(self):
        return f"{self.city} {self.mascot}" if self.city and self.mascot else self.name
