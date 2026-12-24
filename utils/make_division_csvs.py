import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen


parser = argparse.ArgumentParser(
    description="Download NHL standings for a date and write one CSV per division."
)
parser.add_argument("--season", required=True, help="Season, such as 2022-23")
parser.add_argument("--date", required=True, help="Snapshot date, such as 2023-04-14")
parser.add_argument(
    "--label",
    required=True,
    help="Filename label, such as EndOfSeason or Thanksgiving",
)
args = parser.parse_args()

season_match = re.fullmatch(r"(\d{4})-(\d{2})", args.season)
if not season_match:
    parser.error("--season must look like 2022-23")

start_year = int(season_match.group(1))
if int(season_match.group(2)) != (start_year + 1) % 100:
    parser.error("--season must contain consecutive years")

if not re.fullmatch(r"[A-Za-z0-9_-]+", args.label):
    parser.error("--label may contain only letters, numbers, underscores, and hyphens")

date.fromisoformat(args.date)
expected_season_id = int(f"{start_year}{start_year + 1:04d}")

url = f"https://api-web.nhle.com/v1/standings/{args.date}"

request = Request(
    url,
    headers={
        "User-Agent": "HockeyRanks/1.0 (personal research script)",
        "Accept": "application/json",
    },
)
with urlopen(request, timeout=30) as response:
    payload = json.load(response)

rows = payload.get("standings")
if not rows:
    raise ValueError(f"No standings returned for {args.date}")

divisions = defaultdict(list)
for row in rows:
    if row["seasonId"] != expected_season_id:
        raise ValueError(
            f"API returned season {row['seasonId']}, not {expected_season_id}"
        )
    if row["date"] != args.date:
        raise ValueError(f"API returned standings dated {row['date']}, not {args.date}")

    divisions[row["divisionName"]].append(
        (row["divisionSequence"], row["teamName"]["default"])
    )

output_dir = Path(__file__).resolve().parent.parent / "data"
output_dir.mkdir(exist_ok=True)

for division, teams in divisions.items():
    teams.sort()
    ranks = [rank for rank, _ in teams]
    if ranks != list(range(1, len(teams) + 1)):
        raise ValueError(f"Unexpected rank sequence for {division}: {ranks}")

    output_file = output_dir / f"{args.season}-{args.label}-{division}.csv"
    with output_file.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Team", "Rank"])
        writer.writerows((team, rank) for rank, team in teams)

    print(f"Wrote {output_file}")