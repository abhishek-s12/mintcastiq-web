# domain/models/team_alias.py
from django.db import models
from .enums import SportEnum, LeagueEnum
from .ref_team import RefTeam

class RefTeamAlias(models.Model):
    alias = models.CharField(max_length=100)

    sport = models.CharField(
        max_length=20,
        choices=SportEnum.choices
    )

    league = models.CharField(
        max_length=20,
        choices=LeagueEnum.choices
    )

    team = models.ForeignKey(RefTeam, on_delete=models.CASCADE)

    class Meta:
        db_table = "ref_team_alias"
        unique_together = ("alias", "league", "sport")

    def __str__(self):
        return f"{self.alias} → {self.team.name} ({self.league})"
