from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field


NutrientCategory = Literal["carbohydrates", "proteins", "vitamins", "minerals", "fats"]
FoodGroup = Literal["grains", "proteins", "veggies_fruits", "dairy_fats"]
MealType = Literal["breakfast", "lunch", "snack"]
ActivityType = Literal["quiz", "game", "session"]
DayOfWeek = Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]


class ChildBase(BaseModel):
    display_name: str = Field(..., min_length=2, max_length=80, description="Non-identifying first name or sample label")
    age_years: float = Field(..., ge=1.0, le=8.0, description="Child age in years (typically 3 to 6)")
    height_cm: Optional[float] = Field(None, gt=40.0, lt=160.0)
    weight_kg: Optional[float] = Field(None, gt=5.0, lt=50.0)
    growth_note: Optional[str] = Field(None, max_length=255)
    attendance_status: str = Field("Regular", min_length=2, max_length=50)
    awareness_milestone: Optional[str] = Field(None, max_length=120)


class ChildCreate(ChildBase):
    child_code: str = Field(..., min_length=3, max_length=32, pattern=r"^[A-Za-z0-9\-_]+$")
    is_demo: bool = True


class ChildUpdate(BaseModel):
    display_name: Optional[str] = Field(None, min_length=2, max_length=80)
    age_years: Optional[float] = Field(None, ge=1.0, le=8.0)
    height_cm: Optional[float] = Field(None, gt=40.0, lt=160.0)
    weight_kg: Optional[float] = Field(None, gt=5.0, lt=50.0)
    growth_note: Optional[str] = Field(None, max_length=255)
    attendance_status: Optional[str] = Field(None, min_length=2, max_length=50)
    awareness_milestone: Optional[str] = Field(None, max_length=120)


class ChildResponse(ChildBase):
    id: int
    child_code: str
    is_demo: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class NutritionInfoResponse(BaseModel):
    id: int
    nutrient_category: str
    title: str
    role: str
    summary: str
    age_group_note: str
    kid_tip: str

    model_config = ConfigDict(from_attributes=True)


class FoodItemCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=120)
    local_name: Optional[str] = Field(None, max_length=120)
    nutrient_category: NutrientCategory
    food_group: FoodGroup
    is_local_affordable: bool = True
    benefits: str = Field(..., min_length=5, max_length=500)
    serving_tip: Optional[str] = Field(None, max_length=200)


class FoodItemResponse(FoodItemCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


class MealPlanCreate(BaseModel):
    day_of_week: DayOfWeek
    meal_type: MealType
    meal_title: str = Field(..., min_length=3, max_length=180)
    local_ingredients: str = Field(..., min_length=3, max_length=255)
    nutrition_highlight: str = Field(..., min_length=3, max_length=120)
    is_affordable_local: bool = True


class MealPlanResponse(MealPlanCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


class AwarenessActivityCreate(BaseModel):
    activity_type: ActivityType
    title: str = Field(..., min_length=3, max_length=160)
    description: str = Field(..., min_length=5, max_length=1000)
    target_group: str = Field("Ages 3–6", max_length=80)
    content_json: Optional[str] = None
    scheduled_label: Optional[str] = Field(None, max_length=80)


class AwarenessActivityResponse(AwarenessActivityCreate):
    id: int
    is_completed: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class QuizSubmission(BaseModel):
    activity_id: int
    selected_index: int = Field(..., ge=0, le=10)


class QuizResult(BaseModel):
    activity_id: int
    is_correct: bool
    correct_index: int
    explanation: str


class FoodPlateGroupResponse(BaseModel):
    id: str
    label: str
    recommended_share: str
    description: str
    local_examples: list[str]


class FoodPlateResponse(BaseModel):
    title: str
    age_group: str
    variety_importance: str
    groups: list[FoodPlateGroupResponse]


class DashboardStatsResponse(BaseModel):
    is_demo_data: bool
    notice: str
    total_registered_children: int
    total_nutrition_activities: int
    completed_activities: int
    available_food_items: int
    total_meal_plans: int
    parent_awareness_reach_percent: int
