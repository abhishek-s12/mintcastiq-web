# domain/models/team.py
from django.db import models
from .enums import SportEnum, LeagueEnum

class RefTeam(models.Model):
    
    """
    Represents a reference team entity.

    Stores standardized team information including team name,
    sport, league, and optional metadata such as city and
    abbreviation. Used for consistent team identification
    across the application.
    """
    name = models.CharField(max_length=100)

    sport = models.CharField(
        max_length=20,
        choices=SportEnum.choices
    )

    league = models.CharField(
        max_length=20,
        choices=LeagueEnum.choices
    )

    # Optional: city, abbreviation, etc.
    city = models.CharField(max_length=100, null=True, blank=True)
    abbreviation = models.CharField(max_length=10, null=True, blank=True)

    class Meta:
        db_table = "ref_team"
        unique_together = ("league", "sport", "name")

    def __str__(self):
        return f"{self.name} ({self.league})"
