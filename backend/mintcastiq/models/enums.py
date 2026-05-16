from django.db import models

class SportEnum(models.TextChoices):
    BASEBALL = "BASEBALL", "Baseball"
    FOOTBALL = "FOOTBALL", "Football"
    BASKETBALL = "BASKETBALL", "Basketball"
    HOCKEY = "HOCKEY", "Hockey"
    SOCCER = "SOCCER", "Soccer"
    MMA = "MMA", "MMA"
    WRESTLING = "WRESTLING", "Wrestling"
    RACING = "RACING", "Racing"
    TENNIS = "TENNIS", "Tennis"
    GOLF = "GOLF", "Golf"
    __EMPTY__ = "EMPTY", "Empty"


class LeagueEnum(models.TextChoices):
    MLB = "MLB", "Major League Baseball"
    NFL = "NFL", "National Football League"
    NBA = "NBA", "National Basketball Association"
    NHL = "NHL", "National Hockey League"
    MLS = "MLS", "Major League Soccer"
    NPB = "NPB", "Nippon Professional Baseball"
    KBO = "KBO", "Korean Baseball League"
    WNBA = "WNBA", "Women's National Basketball Association"
    CFL = "CFL", "Canadian Football League"
    NCAA_FB = "NCAA-FB", "NCAA Football"
    NCAA_BB = "NCAA-BB", "NCAA Basketball"
    NCAA_BSB = "NCAA-BSB", "NCAA Baseball"
    EPL = "EPL", "English Premier League"
    BUND = "BUND", "Bundesliga"
    __EMPTY__ = "EMPTY", "Empty"
