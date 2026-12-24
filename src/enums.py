from enum import StrEnum

class Conference(StrEnum):
    EAST = "Eastern"
    WEST = "Western"

class Division(StrEnum):
    ATLANTIC = "Atlantic"
    METROPOLITAN = "Metropolitan"
    CENTRAL = "Central"
    PACIFIC = "Pacific"