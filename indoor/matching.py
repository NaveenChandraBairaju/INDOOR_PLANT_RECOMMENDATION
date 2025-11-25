"""Lightweight profile training utilities for adaptive plant scoring."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Sequence

import numpy as np

from plants_data import (
    BENEFIT_TYPES,
    DIFFICULTY_LEVELS,
    HUMIDITY_LEVELS,
    LIGHT_LEVELS,
    PLANT_SIZES,
    PLANTS,
    ROOM_TYPES,
    SPACE_TYPES,
)


FeatureVector = np.ndarray
FeatureProfiles = Dict[str, FeatureVector]


def _build_feature_slices() -> Dict[str, slice]:
    slices: Dict[str, slice] = {}
    cursor = 0

    def register(key: str, length: int) -> None:
        nonlocal cursor
        slices[key] = slice(cursor, cursor + length)
        cursor += length

    register("light", len(LIGHT_LEVELS))
    register("humidity", len(HUMIDITY_LEVELS))
    register("size", len(PLANT_SIZES))
    register("difficulty", len(DIFFICULTY_LEVELS))
    register("benefits", len(BENEFIT_TYPES))
    slices["total_dim"] = slice(0, cursor)
    return slices


FEATURE_SLICES = _build_feature_slices()
FEATURE_DIM = FEATURE_SLICES["total_dim"].stop


def encode_plant(plant) -> FeatureVector:
    """Create a normalized numeric vector for the plant's categorical traits."""
    vector = np.zeros(FEATURE_DIM, dtype=np.float32)

    vector[FEATURE_SLICES["light"].start + LIGHT_LEVELS.index(plant.light_needs)] = 1.0
    vector[
        FEATURE_SLICES["humidity"].start + HUMIDITY_LEVELS.index(plant.humidity)
    ] = 1.0
    vector[FEATURE_SLICES["size"].start + PLANT_SIZES.index(plant.size)] = 1.0
    vector[
        FEATURE_SLICES["difficulty"].start + DIFFICULTY_LEVELS.index(plant.difficulty)
    ] = 1.0

    if plant.benefits:
        benefit_value = 1.0 / len(plant.benefits)
        for benefit in plant.benefits:
            idx = BENEFIT_TYPES.index(benefit.type)
            vector[FEATURE_SLICES["benefits"].start + idx] += benefit_value

    return vector


def _train_profiles(
    plants,
    categories: Sequence[str],
    accessor,
    epochs: int,
    learning_rate: float,
) -> FeatureProfiles:
    profiles: FeatureProfiles = {
        category: np.zeros(FEATURE_DIM, dtype=np.float32) for category in categories
    }

    for _ in range(max(1, epochs)):
        for plant in plants:
            labels: Iterable[str] = accessor(plant)
            if not labels:
                continue
            encoded = encode_plant(plant)
            for label in labels:
                if label not in profiles:
                    continue
                profiles[label] = (1 - learning_rate) * profiles[label] + (
                    learning_rate * encoded
                )

    return profiles


def _normalize_profiles(profiles: FeatureProfiles) -> FeatureProfiles:
    normalized: FeatureProfiles = {}
    for label, vector in profiles.items():
        norm = np.linalg.norm(vector)
        normalized[label] = vector if norm == 0 else vector / norm
    return normalized


@dataclass(frozen=True)
class RecommendationModel:
    space_profiles: FeatureProfiles
    room_profiles: FeatureProfiles
    epochs: int


def train_recommendation_model(
    plants=PLANTS,
    epochs: int = 120,
    learning_rate: float = 0.25,
) -> RecommendationModel:
    space_profiles = _normalize_profiles(
        _train_profiles(
            plants, SPACE_TYPES, lambda plant: plant.suitable_spaces, epochs, learning_rate
        )
    )
    room_profiles = _normalize_profiles(
        _train_profiles(
            plants, ROOM_TYPES, lambda plant: plant.suitable_rooms, epochs, learning_rate
        )
    )
    return RecommendationModel(
        space_profiles=space_profiles, room_profiles=room_profiles, epochs=epochs
    )


def cosine_similarity(vector_a: FeatureVector, vector_b: FeatureVector) -> float:
    denom = (np.linalg.norm(vector_a) * np.linalg.norm(vector_b)) or 1e-8
    return float(np.dot(vector_a, vector_b) / denom)


def score_with_profiles(
    plant_vector: FeatureVector,
    space_type: str,
    room_type: str,
    model: RecommendationModel,
) -> float:
    space_profile = model.space_profiles.get(space_type)
    room_profile = model.room_profiles.get(room_type)

    space_score = cosine_similarity(plant_vector, space_profile) if space_profile is not None else 0.0
    room_score = cosine_similarity(plant_vector, room_profile) if room_profile is not None else 0.0

    return max(0.0, min(1.0, 0.65 * space_score + 0.35 * room_score))


# Precompute vectors for convenience if other modules import this one.
PLANT_VECTORS: Dict[str, FeatureVector] = {
    plant.id: encode_plant(plant) for plant in PLANTS
}

