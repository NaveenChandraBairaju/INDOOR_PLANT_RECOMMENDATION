"""FastAPI web app for plant recommendations using adaptive ML matching."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Dict, List, Tuple

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

from matching import PLANT_VECTORS, score_with_profiles, train_recommendation_model
from plants_data import (
    HUMIDITY_LEVELS,
    LIGHT_LEVELS,
    PLANT_SIZES,
    ROOM_TYPES_BY_SPACE,
    SPACE_TYPES,
    PLANTS,
    Plant,
)

BASE_DIR = Path(__file__).parent

app = FastAPI(title="Perfect Plants", description="AI-powered indoor plant recommendation system")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
MODEL = train_recommendation_model(PLANTS, epochs=160, learning_rate=0.3)


def calculate_environment_score(plant: Plant, conditions: Dict[str, str]) -> float:
    """Score environmental compatibility."""
    score = 0.0
    max_score = 4.0

    # Light needs
    if plant.light_needs == conditions["light"]:
        score += 1.0
    # Partial match for light (one level difference)
    elif abs(LIGHT_LEVELS.index(plant.light_needs) - LIGHT_LEVELS.index(conditions["light"])) == 1:
        score += 0.5

    # Humidity
    if plant.humidity == conditions["humidity"]:
        score += 1.0
    # Partial match for humidity (one level difference)
    elif abs(HUMIDITY_LEVELS.index(plant.humidity) - HUMIDITY_LEVELS.index(conditions["humidity"])) == 1:
        score += 0.5

    # Size
    size_diff = PLANT_SIZES.index(plant.size) - PLANT_SIZES.index(conditions["size"])
    if size_diff == 0:
        score += 1.0
    elif size_diff < 0:  # Plant is smaller than requested
        score += 0.5
    else:  # Plant is larger than requested
        score += 0.2

    return score / max_score

def get_match_label(percent: int) -> str:
    if percent >= 85:
        return "Perfect Match"
    if percent >= 70:
        return "Great Match"
    if percent >= 55:
        return "Good Match"
    return "Consider with Care"


def profile_score(plant: Plant, conditions: Dict[str, str]) -> float:
    vector = PLANT_VECTORS.get(plant.id)
    if vector is None:
        return 0.0
    return score_with_profiles(
        vector, conditions["space_type"], conditions["room_type"], MODEL
    )


def find_recommendations(conditions: Dict[str, str], limit: int = 4) -> List[Dict]:
    """Return ordered list of top matching plants with match metadata."""
    matches: List[Tuple[Plant, float, float]] = []
    for plant in PLANTS:
        if conditions["space_type"] not in plant.suitable_spaces:
            continue
        if conditions["room_type"] not in plant.suitable_rooms:
            continue

        environment_score = calculate_environment_score(plant, conditions)
        if environment_score < 0.35:
            continue

        compatibility_score = profile_score(plant, conditions)
        final_score = (0.65 * compatibility_score) + (0.35 * environment_score)
        matches.append((plant, final_score, environment_score))

    matches.sort(key=lambda pair: pair[1], reverse=True)
    top_matches = matches[:limit]

    results: List[Dict] = []
    for rank, (plant, final_score, env_score) in enumerate(top_matches, start=1):
        percent = round(final_score * 100)
        plant_dict = asdict(plant)
        plant_dict.update(
            match_percent=percent,
            match_label=get_match_label(percent),
            rank=rank,
            env_score=round(env_score * 100),
        )
        results.append(plant_dict)
    return results


def default_conditions() -> Dict[str, str]:
    return {
        "space_type": SPACE_TYPES[0],
        "room_type": ROOM_TYPES_BY_SPACE[SPACE_TYPES[0]][0],
        "light": "medium",
        "humidity": "medium",
        "size": "medium",
    }


def update_conditions_from_source(
    conditions: Dict[str, str], source_getter, query_used_ref: list
) -> None:
    """Update conditions dict from query params or form data."""
    space = source_getter("space_type")
    if space and space in SPACE_TYPES:
        conditions["space_type"] = space
        query_used_ref[0] = True

    room_options = ROOM_TYPES_BY_SPACE[conditions["space_type"]]
    room = source_getter("room_type")
    if room and room in room_options:
        conditions["room_type"] = room
        query_used_ref[0] = True
    else:
        conditions["room_type"] = room_options[0]

    for key, valid_list in [
        ("light", LIGHT_LEVELS),
        ("humidity", HUMIDITY_LEVELS),
        ("size", PLANT_SIZES),
    ]:
        value = source_getter(key)
        if value and value in valid_list:
            conditions[key] = value
            query_used_ref[0] = True


@app.get("/", response_class=HTMLResponse)
async def index_get(request: Request):
    """Handle GET requests with optional query parameters."""
    conditions = default_conditions()
    recommendations: List[Dict] = []
    query_used = [False]

    def get_query_param(key: str) -> str | None:
        return request.query_params.get(key)

    update_conditions_from_source(conditions, get_query_param, query_used)

    if query_used[0]:
        recommendations = find_recommendations(conditions)

    available_rooms = ROOM_TYPES_BY_SPACE[conditions["space_type"]]
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "conditions": conditions,
            "space_types": SPACE_TYPES,
            "room_types": available_rooms,
            "light_levels": LIGHT_LEVELS,
            "humidity_levels": HUMIDITY_LEVELS,
            "plant_sizes": PLANT_SIZES,
            "recommendations": recommendations,
            "room_types_by_space": ROOM_TYPES_BY_SPACE,
            "model_epochs": MODEL.epochs,
        },
    )


@app.post("/", response_class=HTMLResponse)
async def index_post(
    request: Request,
    space_type: str = Form(default=""),
    room_type: str = Form(default=""),
    light: str = Form(default=""),
    humidity: str = Form(default=""),
    size: str = Form(default=""),
):
    """Handle POST requests from the form submission."""
    conditions = default_conditions()
    query_used = [False]

    def get_form_param(key: str) -> str | None:
        form_data = {
            "space_type": space_type,
            "room_type": room_type,
            "light": light,
            "humidity": humidity,
            "size": size,
        }
        value = form_data.get(key)
        return value if value else conditions.get(key)

    update_conditions_from_source(conditions, get_form_param, query_used)
    recommendations = find_recommendations(conditions)

    available_rooms = ROOM_TYPES_BY_SPACE[conditions["space_type"]]
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "conditions": conditions,
            "space_types": SPACE_TYPES,
            "room_types": available_rooms,
            "light_levels": LIGHT_LEVELS,
            "humidity_levels": HUMIDITY_LEVELS,
            "plant_sizes": PLANT_SIZES,
            "recommendations": recommendations,
            "room_types_by_space": ROOM_TYPES_BY_SPACE,
            "model_epochs": MODEL.epochs,
        },
    )


if __name__ == "__main__":
    import uvicorn

    print("\n" + "="*50)
    print("🌿 Perfect Plants - FastAPI Server Starting...")
    print("="*50)
    print("📍 Server running at: http://localhost:8000")
    print("📍 Open http://localhost:8000 in your browser!")
    print("="*50 + "\n")
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
