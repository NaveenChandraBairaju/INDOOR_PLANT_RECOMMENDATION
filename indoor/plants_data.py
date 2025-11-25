"""Static plant dataset and shared enumerations for the FastAPI app."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


LightLevel = str
HumidityLevel = str
PlantSize = str
Difficulty = str
SpaceType = str
RoomType = str


@dataclass(frozen=True)
class PlantBenefit:
    type: str
    description: str


@dataclass(frozen=True)
class Plant:
    id: str
    name: str
    scientific_name: str
    image: str
    light_needs: LightLevel
    humidity: HumidityLevel
    size: PlantSize
    difficulty: Difficulty
    description: str
    care_instructions: List[str]
    benefits: List[PlantBenefit] = field(default_factory=list)
    suitable_spaces: List[SpaceType] = field(default_factory=list)
    suitable_rooms: List[RoomType] = field(default_factory=list)


LIGHT_LEVELS: List[LightLevel] = ["low", "medium", "bright-indirect", "direct"]
HUMIDITY_LEVELS: List[HumidityLevel] = ["low", "medium", "high"]
PLANT_SIZES: List[PlantSize] = ["small", "medium", "large"]
DIFFICULTY_LEVELS: List[Difficulty] = ["beginner", "intermediate", "expert"]
SPACE_TYPES: List[SpaceType] = ["house", "office", "industry", "retail", "healthcare"]
BENEFIT_TYPES: List[str] = [
    "air-purification",
    "humidity-control",
    "aesthetic",
    "stress-reduction",
    "oxygen-production",
]

ROOM_TYPES_BY_SPACE = {
    "house": ["living-room", "bedroom", "bathroom", "kitchen", "dining-room"],
    "office": ["office-room", "meeting-room", "reception", "workspace"],
    "industry": ["workspace", "office-room", "reception"],
    "retail": ["lobby", "workspace"],
    "healthcare": ["reception", "lobby", "office-room"],
}

ROOM_TYPES: List[RoomType] = sorted(
    {room for rooms in ROOM_TYPES_BY_SPACE.values() for room in rooms}
)


def _benefit(b_type: str, description: str) -> PlantBenefit:
    return PlantBenefit(type=b_type, description=description)


air_purification = _benefit(
    "air-purification",
    "Removes common indoor pollutants like formaldehyde and benzene",
)
humidity_control = _benefit(
    "humidity-control",
    "Helps maintain optimal humidity through natural transpiration",
)
aesthetic = _benefit("aesthetic", "Adds natural beauty and creates a calming atmosphere")
stress_reduction = _benefit(
    "stress-reduction",
    "Proven to reduce stress levels and improve mood",
)
oxygen_production = _benefit(
    "oxygen-production", "Excellent oxygen producer, improving air quality day and night"
)


PLANTS: List[Plant] = [
    Plant(
        id="1",
        name="Snake Plant",
        scientific_name="Sansevieria trifasciata",
        image="https://media.istockphoto.com/id/1247359811/photo/close-up-of-snake-plants-for-sale.jpg?s=1024x1024&w=is&k=20&c=0dJn1bfDVDBgY1EVYJDkecx_YYe2oMBCdiE5klRMhCo=",
        light_needs="low",
        humidity="low",
        size="medium",
        difficulty="beginner",
        description="One of the most tolerant and low-maintenance indoor plants.",
        care_instructions=[
            "Water every 2-6 weeks",
            "Tolerates low light but grows faster in bright indirect light",
            "Can survive in any humidity level",
            "Rarely needs repotting",
        ],
        benefits=[air_purification, oxygen_production],
        suitable_spaces=["house", "office", "healthcare", "retail", "industry"],
        suitable_rooms=[
            "bedroom",
            "office-room",
            "living-room",
            "workspace",
            "reception",
            "meeting-room",
        ],
    ),
    Plant(
        id="2",
        name="Monstera Deliciosa",
        scientific_name="Monstera deliciosa",
        image="https://plus.unsplash.com/premium_photo-1669148911895-a95de51d09ca?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NXx8bW9uc3RlcmElMjBkZWxpY2lvc2F8ZW58MHx8MHx8fDA%3D",
        light_needs="bright-indirect",
        humidity="high",
        size="large",
        difficulty="intermediate",
        description="Tropical statement plant known for its split leaves.",
        care_instructions=[
            "Water when top 2-3 inches of soil is dry",
            "Prefers bright, indirect light",
            "Enjoys high humidity",
            "Regular misting recommended",
        ],
        benefits=[aesthetic, humidity_control],
        suitable_spaces=["house", "office", "healthcare"],
        suitable_rooms=["living-room", "reception", "lobby", "workspace"],
    ),
    Plant(
        id="3",
        name="Peace Lily",
        scientific_name="Spathiphyllum",
        image="https://media.istockphoto.com/id/1456006547/photo/air-puryfing-house-plants-in-home-concept-spathiphyllum-are-commonly-known-as-spath-or-peace.jpg?s=1024x1024&w=is&k=20&c=iM_K5CRoX3YMZ8J5a45ybatoqdtYnEr08VAB0tjXb5Y=",
        light_needs="medium",
        humidity="medium",
        size="medium",
        difficulty="beginner",
        description="Elegant white flowers and glossy leaves for homes and offices.",
        care_instructions=[
            "Keep soil consistently moist",
            "Tolerates low to medium light",
            "Drooping leaves indicate need for water",
            "Clean leaves monthly",
        ],
        benefits=[air_purification, humidity_control, stress_reduction],
        suitable_spaces=["house", "office", "healthcare", "retail"],
        suitable_rooms=[
            "living-room",
            "office-room",
            "reception",
            "bedroom",
            "workspace",
            "lobby",
        ],
    ),
    Plant(
        id="4",
        name="ZZ Plant",
        scientific_name="Zamioculcas zamiifolia",
        image="https://as1.ftcdn.net/v2/jpg/15/96/95/98/1000_F_1596959803_Yz3uU2eXyH63LmDcMesk1LpuTMtG0LV9.jpg",
        light_needs="low",
        humidity="low",
        size="medium",
        difficulty="beginner",
        description="Hardy and drought-tolerant, ideal for low-light environments.",
        care_instructions=[
            "Water when soil is completely dry",
            "Tolerates very low light conditions",
            "Can handle dry air",
            "Very resistant to pests",
        ],
        benefits=[air_purification, stress_reduction],
        suitable_spaces=["house", "office", "industry", "retail", "healthcare"],
        suitable_rooms=[
            "office-room",
            "workspace",
            "reception",
            "meeting-room",
            "living-room",
        ],
    ),
    Plant(
        id="5",
        name="Pothos",
        scientific_name="Epipremnum aureum",
        image="https://as1.ftcdn.net/jpg/15/68/87/88/1000_F_1568878874_uKW6FQ0g9HfxxJ38L2DKw9BwUPdFtNYr.jpg",
        light_needs="medium",
        humidity="medium",
        size="small",
        difficulty="beginner",
        description="Fast-growing vine perfect for hanging baskets or climbing.",
        care_instructions=[
            "Water when top inch of soil is dry",
            "Adaptable to various light conditions",
            "Can grow in water or soil",
            "Trim regularly to control growth",
        ],
        benefits=[air_purification, aesthetic],
        suitable_spaces=["house", "office", "retail", "healthcare"],
        suitable_rooms=[
            "living-room",
            "kitchen",
            "office-room",
            "workspace",
            "reception",
        ],
    ),
    Plant(
        id="6",
        name="Chinese Evergreen",
        scientific_name="Aglaonema",
        image="https://media.gettyimages.com/id/1412949462/photo/red-aglaonema.jpg?s=612x612&w=0&k=20&c=qO2LCQaD7yQBqQgvE28amXId-BCHVfXi-DkoYQfL1V4=",
        light_needs="low",
        humidity="medium",
        size="small",
        difficulty="beginner",
        description="Decorative plant with variegated leaves for indoor spaces.",
        care_instructions=[
            "Keep soil lightly moist",
            "Grows well in low light",
            "Prefers warm temperatures",
            "Avoid cold drafts",
        ],
        benefits=[air_purification, aesthetic],
        suitable_spaces=["house", "office", "healthcare"],
        suitable_rooms=["bedroom", "office-room", "living-room", "workspace"],
    ),
    Plant(
        id="7",
        name="Rubber Plant",
        scientific_name="Ficus elastica",
        image="https://www.ugaoo.com/cdn/shop/products/GroPot_997d008c-0bd8-4ec4-8540-498d4c9338f3.jpg?v=1706609471&width=1000",
        light_needs="bright-indirect",
        humidity="medium",
        size="large",
        difficulty="intermediate",
        description="Glossy, deep-green leaves make this plant a bold focal point for living rooms.",
        care_instructions=[
            "Prefers bright, filtered light",
            "Water when the top inch of soil is dry",
            "Wipe leaves monthly to remove dust",
            "Provide moderate humidity",
        ],
        benefits=[aesthetic, air_purification],
        suitable_spaces=["house", "office", "retail"],
        suitable_rooms=["living-room", "office-room", "reception", "lobby"],
    ),
    Plant(
        id="8",
        name="Spider Plant",
        scientific_name="Chlorophytum comosum",
        image="https://bhoomigardencentre.com/wp-content/uploads/2023/12/Spider-Plant-in-hanging-pot-1.jpg",
        light_needs="medium",
        humidity="medium",
        size="small",
        difficulty="beginner",
        description="Graceful arching leaves with baby offshoots make it a classic hanging basket choice.",
        care_instructions=[
            "Keep soil lightly moist",
            "Thrives in bright, indirect light but tolerates shade",
            "Trim brown tips as needed",
            "Repot when crowded with pups",
        ],
        benefits=[air_purification, stress_reduction],
        suitable_spaces=["house", "office", "healthcare"],
        suitable_rooms=["kitchen", "living-room", "workspace", "reception"],
    ),
    Plant(
        id="9",
        name="Aloe Vera",
        scientific_name="Aloe barbadensis miller",
        image="https://media.istockphoto.com/id/1220117733/photo/aloe-vera-plant-in-bathroom.jpg?s=612x612&w=0&k=20&c=EFPdKlvLoJGVEysR1E6SlAcmAyKl0WQpGC9_jzV-FEc=",
        light_needs="bright-indirect",
        humidity="low",
        size="small",
        difficulty="beginner",
        description="Succulent with medicinal gel-filled leaves; perfect for sunny windowsills.",
        care_instructions=[
            "Allow soil to dry completely between waterings",
            "Needs bright light, including some direct sun",
            "Use cactus or succulent soil mix",
            "Avoid cold drafts",
        ],
        benefits=[stress_reduction, aesthetic],
        suitable_spaces=["house", "office", "retail"],
        suitable_rooms=["kitchen", "living-room", "workspace", "reception"],
    ),
    Plant(
        id="10",
        name="Boston Fern",
        scientific_name="Nephrolepis exaltata",
        image="https://hort.extension.wisc.edu/files/2015/12/BostonFern-hanging.jpg",
        light_needs="medium",
        humidity="high",
        size="medium",
        difficulty="intermediate",
        description="Lush fronds add softness and movement, ideal for bathrooms or humid spaces.",
        care_instructions=[
            "Keep soil consistently moist but not soggy",
            "Enjoys bright, indirect light",
            "Mist regularly or use a humidity tray",
            "Trim away dead fronds",
        ],
        benefits=[humidity_control, air_purification],
        suitable_spaces=["house", "office", "healthcare", "retail"],
        suitable_rooms=["bathroom", "living-room", "reception", "workspace"],
    ),
    Plant(
        id="11",
        name="Fiddle Leaf Fig",
        scientific_name="Ficus lyrata",
        image="https://media.gettyimages.com/id/1159745057/photo/cute-corgi-dog-laying-on-couch-indoors-next-to-fiddle-leaf-fig.jpg?s=612x612&w=0&k=20&c=3jYo4z5XNS8LNG-Vsa1Uq28kNrnTt3vqDSWWPPyAgXE=",
        light_needs="bright-indirect",
        humidity="medium",
        size="large",
        difficulty="intermediate",
        description="Dramatic, violin-shaped leaves make this plant a designer favorite.",
        care_instructions=[
            "Provide bright, filtered light",
            "Water when top 2 inches of soil are dry",
            "Rotate plant monthly for even growth",
            "Avoid sudden temperature changes",
        ],
        benefits=[aesthetic, stress_reduction],
        suitable_spaces=["house", "office", "retail"],
        suitable_rooms=["living-room", "office-room", "reception", "lobby"],
    ),
    Plant(
        id="12",
        name="Lavender",
        scientific_name="Lavandula angustifolia",
        image="https://media.istockphoto.com/id/479844966/photo/flower-pot-on-the-windowsill.jpg?s=612x612&w=0&k=20&c=5JKC9Y6bLidUEFqeC8f0BS-A9JAgooaNfp72BHvCNm8=",
        light_needs="direct",
        humidity="low",
        size="small",
        difficulty="intermediate",
        description="Fragrant purple blooms bring a calming spa-like aroma to sunny indoor spots.",
        care_instructions=[
            "Needs 6+ hours of direct sunlight",
            "Plant in well-draining soil",
            "Water only when soil is dry",
            "Prune after flowering to encourage growth",
        ],
        benefits=[stress_reduction, oxygen_production],
        suitable_spaces=["house", "retail", "healthcare"],
        suitable_rooms=["living-room", "kitchen", "reception", "lobby"],
    ),
    Plant(
        id="13",
        name="English Ivy",
        scientific_name="Hedera helix",
        image="https://media.istockphoto.com/id/944859988/photo/wooden-drawer-shelves.jpg?s=612x612&w=0&k=20&c=j5YVC9jjRcR-69B21CdIncOhr4oCWIHYztoYjZD35gY=",
        light_needs="medium",
        humidity="medium",
        size="small",
        difficulty="intermediate",
        description="Trailing vine that purifies air and works well in hanging baskets or shelves.",
        care_instructions=[
            "Keep soil evenly moist",
            "Prefers bright, indirect light",
            "Provide occasional misting",
            "Trim to control growth",
        ],
        benefits=[air_purification, humidity_control],
        suitable_spaces=["house", "office", "healthcare", "retail"],
        suitable_rooms=["living-room", "workspace", "reception", "lobby", "bathroom"],
    ),
    Plant(
        id="14",
        name="Jade Plant",
        scientific_name="Crassula ovata",
        image="https://media.istockphoto.com/id/1153817766/photo/succulent-houseplant-crassula-in-a-pot-on-a-wooden-blue-background.jpg?s=1024x1024&w=is&k=20&c=5z7kCaFyEgXj9kQPIp_8PUrBGlGDeSbjQ9NLxj8cCms=",
        light_needs="bright-indirect",
        humidity="low",
        size="small",
        difficulty="beginner",
        description="Succulent with thick leaves symbolizing prosperity; ideal for desks.",
        care_instructions=[
            "Needs bright light, some direct sun",
            "Water deeply but infrequently",
            "Use fast-draining soil",
            "Fertilize sparingly in spring",
        ],
        benefits=[stress_reduction, aesthetic],
        suitable_spaces=["house", "office", "retail"],
        suitable_rooms=["office-room", "workspace", "living-room", "reception"],
    ),
    Plant(
        id="15",
        name="Bird of Paradise",
        scientific_name="Strelitzia reginae",
        image="https://media.istockphoto.com/id/2147698913/photo/large-mid-century-styled-restaurant-bar-with-tables-and-chairs-stools-benches-ceiling.jpg?s=1024x1024&w=is&k=20&c=RxuiacKUGsyPNjVG2CjjMwU4KKjzgTqihQFWgsaYOMk=",
        light_needs="bright-indirect",
        humidity="medium",
        size="large",
        difficulty="intermediate",
        description="Tropical statement plant with dramatic leaves resembling bird wings.",
        care_instructions=[
            "Provide bright light with some direct sun",
            "Water when top 2 inches are dry",
            "Feed monthly in growing season",
            "Wipe leaves to keep glossy",
        ],
        benefits=[aesthetic, stress_reduction],
        suitable_spaces=["house", "office", "retail", "industry"],
        suitable_rooms=["living-room", "lobby", "reception", "workspace"],
    ),
    Plant(
        id="16",
        name="Calathea Orbifolia",
        scientific_name="Goeppertia orbifolia",
        image="https://media.istockphoto.com/id/1403432586/photo/woman-waters-houseplants-lot-of-plants-in-a-cozy-modern-flat.jpg?s=612x612&w=0&k=20&c=QOvkL3hs8cH5P1GYBNkTf6xBeZJ98_vqrQRtxzqImTQ=",
        light_needs="medium",
        humidity="high",
        size="medium",
        difficulty="intermediate",
        description="Striking round leaves with silvery stripes, perfect for humid rooms.",
        care_instructions=[
            "Keep soil evenly moist with filtered water",
            "Avoid direct sunlight",
            "Maintain high humidity with misting",
            "Keep away from drafts",
        ],
        benefits=[humidity_control, stress_reduction],
        suitable_spaces=["house", "office", "healthcare"],
        suitable_rooms=["bedroom", "living-room", "bathroom", "reception"],
    ),
    Plant(
        id="17",
        name="Philodendron Brasil",
        scientific_name="Philodendron hederaceum 'Brasil'",
        image="https://dukaan.b-cdn.net/700x700/webp/730950/570a0a01-8039-4174-b518-9bf54edfe5fb/onlineplantscart-1b446d2b-a975-4247-b499-5a27827fd65e.jpg",
        light_needs="medium",
        humidity="medium",
        size="small",
        difficulty="beginner",
        description="Variegated heart-shaped leaves add a vibrant trailing accent.",
        care_instructions=[
            "Water when top inch is dry",
            "Thrives in bright, indirect light",
            "Pinch stems to encourage bushiness",
            "Provide support if training to climb",
        ],
        benefits=[aesthetic, stress_reduction],
        suitable_spaces=["house", "office", "retail"],
        suitable_rooms=["living-room", "workspace", "reception", "bedroom"],
    ),
    Plant(
        id="18",
        name="Areca Palm",
        scientific_name="Dypsis lutescens",
        image="https://media.gettyimages.com/id/1457145839/photo/green-potted-chamaedorea-houseplants-against-white-wall-background.jpg?s=612x612&w=0&k=20&c=ELXiaOjVYWbtHwg0Q-6VqtUCuBRBjKu4wmgplgOSHi0=",
        light_needs="bright-indirect",
        humidity="medium",
        size="large",
        difficulty="beginner",
        description="Feathery fronds create a tropical feel while improving humidity.",
        care_instructions=[
            "Water when top inch of soil is dry",
            "Provide bright indirect light",
            "Mist regularly to prevent brown tips",
            "Repot every 2-3 years",
        ],
        benefits=[humidity_control, air_purification],
        suitable_spaces=["house", "office", "healthcare", "retail"],
        suitable_rooms=["living-room", "reception", "lobby", "workspace"],
    ),
    Plant(
        id="19",
        name="Herb Mix",
        scientific_name="Ocimum basilicum & Mentha sp.",
        image="https://t3.ftcdn.net/jpg/17/66/15/80/240_F_1766158013_8HPNwAXS6URuszlLy8UnEYr7MTPdFlvo.jpg",
        light_needs="bright-indirect",
        humidity="medium",
        size="small",
        difficulty="beginner",
        description="Combined planter of basil and mint that provides fresh culinary herbs indoors.",
        care_instructions=[
            "Needs 5+ hours of bright light",
            "Keep soil evenly moist",
            "Harvest regularly to encourage growth",
            "Fertilize lightly every month",
        ],
        benefits=[aesthetic, oxygen_production],
        suitable_spaces=["house", "retail", "office"],
        suitable_rooms=["kitchen", "dining-room", "living-room", "reception"],
    ),
    Plant(
        id="20",
        name="Lucky Bamboo",
        scientific_name="Dracaena sanderiana",
        image="https://www.ugaoo.com/cdn/shop/files/Lucky_Bamboo_3_Layer_copy.jpg?v=1758701120&width=1000",
        light_needs="low",
        humidity="medium",
        size="small",
        difficulty="beginner",
        description="Symbolic arrangement that grows in water or soil and thrives in low light.",
        care_instructions=[
            "Keep roots submerged in clean water",
            "Change water every two weeks",
            "Avoid direct sunlight",
            "Add pebbles for support",
        ],
        benefits=[stress_reduction, aesthetic],
        suitable_spaces=["house", "office", "retail", "healthcare"],
        suitable_rooms=["office-room", "reception", "workspace", "bedroom"],
    ),
]


