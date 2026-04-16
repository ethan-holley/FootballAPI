# Football Analytics API

## Overview
The Football Analytics API is a backend project built with FastAPI that serves structured football player data through RESTful endpoints.

The API supports player lookup, filtering by position and year, and aggregation of statistics by position. It is designed to simulate a real-world sports analytics backend system using clean data modeling and queryable endpoints.

---

## Features
- Retrieve all players
- Filter players by position and/or year
- Retrieve a single player by name
- Retrieve player stats for a specific year
- List all available positions
- Aggregate totals by position
- Aggregate totals by position and year
- Interactive API documentation (Swagger UI)

---

## Tech Stack
- Python
- FastAPI
- JSON (data storage)

---

## Project Structure
```text
FootballAPI/
│
├── data/
│   └── players.json
│
├── main.py
└── README.md
```

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/ethan-holley/FootballAPI.git
cd FootballAPI
```

### 2. Install dependencies
```bash
pip install fastapi uvicorn
```

### 3. Start the server
```bash
python3 -m uvicorn main:app --reload
```

### 4. Open in browser
- API Docs: http://127.0.0.1:8000/docs
- Homepage: http://127.0.0.1:8000/

---

## Example Endpoints

| Endpoint | Description |
|----------|-------------|
| /players | Get all players |
| /players?position=QB | Filter by position |
| /players?year=2024 | Filter by year |
| /players/{name} | Get player details |
| /players/{name}/{year} | Get player stats for a year |
| /positions | List all positions |
| /totals/{position} | Get totals by position |
| /totals/{position}?year=2024 | Totals filtered by year |

---

## Sample Response

### /totals/QB?year=2024
```json
{
  "position": "QB",
  "year": "2024",
  "totals": {
    "G": 23,
    "GS": 21,
    "COMP": 460,
    "ATT": 705,
    "pYDS": 5500,
    "pTD": 44,
    "pINT": 15,
    "rATT": 110,
    "rYDS": 320,
    "rTD": 5
  }
}
```

---

## Notes
- This project uses synthetic data for demonstration purposes.
- Inspired by real-world sports analytics workflows.
- Focused on backend API design, filtering logic, and aggregation.

---

## Author
Ethan Holley
