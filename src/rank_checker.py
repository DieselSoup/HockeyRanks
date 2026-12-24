import pandas;
from .enums import Conference, Division

def thanksg_eos_league(season: str) :

    df_eos = pandas.read_csv(f"./data/{season}-EndOfSeason.csv")
    df_thanksgiving = pandas.read_csv(f"./data/{season}-Thanksgiving.csv")
    df_compare_ranks = pandas.merge(df_thanksgiving, df_eos, on=["Team"])
    df_compare_ranks.columns = ["Team", "Thanksgiving Rank", "End of Season Rank"]
    df_same_rank = df_compare_ranks[df_compare_ranks["Thanksgiving Rank"] == df_compare_ranks["End of Season Rank"]]

    print("Side by side ranks:")
    print(df_compare_ranks)
    print("\n")
    print("Teams with same rank:")
    print(df_same_rank)
    print("\n")
    print("% teams with same rank: ", (len(df_same_rank)/len(df_compare_ranks))*100,"%")

def thanksg_eos_conference(season: str, conference: Conference) -> pandas.DataFrame:
    df = pandas.DataFrame()
    return df

def thanksg_eos_division(season: str, division: Division):
    df_eos = pandas.read_csv(f"./data/{season}-EndOfSeason-{division}.csv")
    df_thanksgiving = pandas.read_csv(f"./data/{season}-Thanksgiving-{division}.csv")
    df_compare_ranks = pandas.merge(df_thanksgiving, df_eos, on=["Team"])
    df_compare_ranks.columns = ["Team", "Thanksgiving Rank", "End of Season Rank"]
    df_same_rank = df_compare_ranks[df_compare_ranks["Thanksgiving Rank"] == df_compare_ranks["End of Season Rank"]]
    df_within_one_rank = df_compare_ranks[abs(df_compare_ranks["Thanksgiving Rank"] - df_compare_ranks["End of Season Rank"]) <= 1]

    print("Side by side ranks:")
    print(df_compare_ranks)
    print("\n")
    print("Teams with same rank:")
    print(df_same_rank)
    print("\n")
    print("% teams with same rank: ", round((len(df_same_rank)/len(df_compare_ranks))*100, 2),"%")
    print("\n")
    print("Teams within one rank:")
    print(df_within_one_rank)
    print("\n")
    print("% teams within one rank: ", round((len(df_within_one_rank)/len(df_compare_ranks))*100, 2),"%")