# domain/models/team_alias.py
from django.db import models
from .ref_team import Team


class TeamAlias(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    alias = models.CharField(max_length=128)
    sport = models.CharField(max_length=32)

    class Meta:
        db_table = "ref_team_alias"
        unique_together = ("team", "alias")

    def __str__(self):
        return f"{self.alias} → {self.team.name} ({self.sport})"
