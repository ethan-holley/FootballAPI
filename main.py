from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
import json

app = FastAPI(
    title="Football Analytics API",
    description="A FastAPI backend that serves football player statistics, position filters, year filters, and aggregate totals using synthetic data.",
    version="1.0.0"
)

# Load data once at startup
with open("data/players.json", "r") as f:
    players_data = json.load(f)


@app.get("/", response_class=HTMLResponse, tags=["General"], summary="API homepage")
def root():
    return """
    <html>
        <head>
            <title>Football Analytics API</title>
        </head>
        <body style="font-family: Arial, sans-serif; margin: 40px;">
            <h1>Football Analytics API</h1>
            <p>A FastAPI backend serving synthetic football player and position statistics.</p>
            <h2>Quick Links</h2>
            <ul>
                <li><a href="/docs">Interactive Docs</a></li>
                <li><a href="/players">All Players</a></li>
                <li><a href="/positions">All Positions</a></li>
                <li><a href="/totals/QB">QB Totals</a></li>
            </ul>
        </body>
    </html>
    """


@app.get(
    "/players",
    tags=["Players"],
    summary="Get all players",
    description="Returns all players. You can optionally filter by position and/or year."
)
def get_players(
    position: str = Query(default=None, description="Filter by position, e.g. QB or RB"),
    year: str = Query(default=None, description="Filter by year, e.g. 2024")
):
    result = list(players_data.values())

    if position:
        result = [
            player for player in result
            if player["position"].lower() == position.lower()
        ]

    if year:
        filtered = []
        for player in result:
            stats_for_year = [
                stat for stat in player["stats"]
                if stat["YR"] == year
            ]
            if stats_for_year:
                filtered.append({
                    "name": player["name"],
                    "position": player["position"],
                    "years": [year]
                })
        return filtered

    return [
        {
            "name": player["name"],
            "position": player["position"],
            "years": [stat["YR"] for stat in player["stats"]]
        }
        for player in result
    ]


@app.get(
    "/players/{player_name}",
    tags=["Players"],
    summary="Get a player by name",
    description="Returns full player information, including all available yearly stats."
)
def get_player(player_name: str):
    for player in players_data.values():
        if player["name"].lower() == player_name.lower():
            return player
    raise HTTPException(status_code=404, detail="Player not found")


@app.get(
    "/players/{player_name}/{year}",
    tags=["Players"],
    summary="Get a player's stats for a specific year",
    description="Returns a single player's stats filtered to one year."
)
def get_player_by_year(player_name: str, year: str):
    for player in players_data.values():
        if player["name"].lower() == player_name.lower():
            stats_for_year = [stat for stat in player["stats"] if stat["YR"] == year]
            if not stats_for_year:
                raise HTTPException(status_code=404, detail="No stats found for that year")
            return {
                "name": player["name"],
                "position": player["position"],
                "stats": stats_for_year
            }
    raise HTTPException(status_code=404, detail="Player not found")


@app.get(
    "/positions",
    tags=["Positions"],
    summary="List all positions",
    description="Returns all unique positions available in the dataset."
)
def get_positions():
    positions = sorted({player["position"] for player in players_data.values()})
    return {"positions": positions}


@app.get(
    "/positions/{position}",
    tags=["Positions"],
    summary="Get players by position",
    description="Returns all players for a given position."
)
def get_players_by_position(position: str):
    result = [
        {
            "name": player["name"],
            "position": player["position"],
            "years": [stat["YR"] for stat in player["stats"]]
        }
        for player in players_data.values()
        if player["position"].lower() == position.lower()
    ]

    if not result:
        raise HTTPException(status_code=404, detail="Position not found")

    return result


@app.get(
    "/totals/{position}",
    tags=["Totals"],
    summary="Get totals by position",
    description="Returns aggregate totals for a position, optionally filtered by year."
)
def get_totals(
    position: str,
    year: str = Query(default=None, description="Optional year filter, e.g. 2024")
):
    players = [
        player for player in players_data.values()
        if player["position"].lower() == position.lower()
    ]

    if not players:
        raise HTTPException(status_code=404, detail="Position not found")

    totals = {}

    for player in players:
        for stat in player["stats"]:
            if year and stat["YR"] != year:
                continue

            for key, value in stat.items():
                if key == "YR":
                    continue
                if isinstance(value, (int, float)):
                    totals[key] = totals.get(key, 0) + value

    if not totals:
        raise HTTPException(status_code=404, detail="No stats found for that position/year")

    return {
        "position": position.upper(),
        "year": year if year else "all",
        "totals": totals
    }