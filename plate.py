from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.models.models import FoodItem
from app.schemas.schemas import FoodPlateGroupResponse, FoodPlateResponse

router = APIRouter(prefix="/api/plate", tags=["Healthy Food Plate"])

PLATE_METADATA = [
    {
        "id": "grains",
        "label": "Grains & Millets",
        "recommended_share": "35%",
        "description": "Provides steady daily energy for active play and brain focus.",
        "fallback_examples": ["Ragi Mudde / Malt", "Steamed Rice", "Whole Wheat Roti", "Poha"],
    },
    {
        "id": "veggies_fruits",
        "label": "Fruits & Vegetables",
        "recommended_share": "30%",
        "description": "Supplies vitamins, minerals, and fiber for immunity and healthy digestion.",
        "fallback_examples": ["Spinach (Palak)", "Carrot & Pumpkin", "Ripe Papaya", "Banana & Guava"],
    },
    {
        "id": "proteins",
        "label": "Pulses & Proteins",
        "recommended_share": "20%",
        "description": "Builds strong muscles and supports healthy growth in early childhood.",
        "fallback_examples": ["Moong Dal", "Toor Dal Sambar", "Boiled Egg", "Sprouted Chana"],
    },
    {
        "id": "dairy_fats",
        "label": "Milk, Dairy & Healthy Fats",
        "recommended_share": "15%",
        "description": "Supplies calcium, protein, and Vitamin B12 for strong bones and brain development. For lactose intolerance, use curd, buttermilk, or fortified soy milk.",
        "fallback_examples": ["Plain Warm Milk", "Ragi Milk", "Milk Porridge", "Fresh Curd", "1 tsp Homemade Ghee"],
    },
]


@router.get("/", response_model=FoodPlateResponse)
def get_healthy_food_plate(db: Session = Depends(get_db)):
    """Retrieve balanced food plate proportions and food group details."""
    foods = db.query(FoodItem).all()
    grouped = {}
    for food in foods:
        grouped.setdefault(food.food_group, []).append(food.name)

    groups = [
        FoodPlateGroupResponse(
            id=meta["id"],
            label=meta["label"],
            recommended_share=meta["recommended_share"],
            description=meta["description"],
            local_examples=grouped.get(meta["id"]) or meta["fallback_examples"],
        )
        for meta in PLATE_METADATA
    ]

    return FoodPlateResponse(
        title="NutriKids Balanced Indian Food Plate",
        age_group="Ages 3–6",
        variety_importance=(
            "No single food contains every nutrient a growing child needs. "
            "Combining grains, pulses, colorful vegetables, fruits, and dairy daily builds strength and immunity."
        ),
        groups=groups,
    )
