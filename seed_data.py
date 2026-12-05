import json
from sqlalchemy.orm import Session
from app.models.models import (
    AnganwadiWorker,
    AwarenessActivity,
    ChildRecord,
    FoodItem,
    NutritionInfo,
    WeeklyMealPlan,
)


def seed_database(db: Session):
    """Populate initial educational, food, meal plan, and sample demo records if empty."""
    if db.query(NutritionInfo).count() == 0:
        nutrients = [
            NutritionInfo(
                nutrient_category="carbohydrates",
                title="Carbohydrates",
                role="Energy Givers",
                summary="Give children aged 3–6 steady energy to run, play, learn rhymes, and stay active all day.",
                age_group_note="Serve whole grains and millets like ragi, wheat, and rice in small portions.",
                kid_tip="Carbohydrates are fuel for your body engine!",
            ),
            NutritionInfo(
                nutrient_category="proteins",
                title="Proteins",
                role="Body Builders",
                summary="Help build strong muscles, repair tissues, and support healthy height and weight growth.",
                age_group_note="Include dal, boiled eggs, milk, curd, or sprouts daily.",
                kid_tip="Proteins are tiny building blocks that help you grow taller!",
            ),
            NutritionInfo(
                nutrient_category="vitamins",
                title="Vitamins",
                role="Body Protectors",
                summary="Keep eyes bright, skin healthy, and protect children from seasonal colds and infections.",
                age_group_note="Offer colorful seasonal fruits and vegetables like papaya, carrot, and guava.",
                kid_tip="Eat rainbow-colored fruits and veggies for super powers!",
            ),
            NutritionInfo(
                nutrient_category="minerals",
                title="Minerals",
                role="Bone & Blood Helpers",
                summary="Calcium builds strong teeth and bones, while iron keeps blood healthy so kids feel active.",
                age_group_note="Pair ragi, spinach, and jaggery with vitamin C foods like amla or lemon.",
                kid_tip="Green leaves, ragi, and jaggery keep bones and blood strong!",
            ),
            NutritionInfo(
                nutrient_category="fats",
                title="Healthy Fats",
                role="Brain & Warmth Helpers",
                summary="Small amounts of natural fats support brain development and help absorb vitamins A and D.",
                age_group_note="Add 1 teaspoon of homemade ghee or crushed groundnuts to meals.",
                kid_tip="One spoon of ghee or a few peanuts helps your brain shine!",
            ),
        ]
        db.add_all(nutrients)

    if db.query(FoodItem).count() == 0:
        foods = [
            FoodItem(
                name="Ragi (Finger Millet)",
                local_name="ರಾಗಿ (Ragi)",
                nutrient_category="minerals",
                food_group="grains",
                is_local_affordable=True,
                benefits="Rich in calcium and iron for strong bones, teeth, and steady energy.",
                serving_tip="Serve as warm ragi malt with milk or soft ragi mudde.",
            ),
            FoodItem(
                name="Moong Dal",
                local_name="ಹೆಸರು ಬೇಳೆ (Hesaru Bele)",
                nutrient_category="proteins",
                food_group="proteins",
                is_local_affordable=True,
                benefits="Easy-to-digest plant protein ideal for toddlers and preschoolers.",
                serving_tip="Cook as soft moong dal khichdi with 1 tsp ghee.",
            ),
            FoodItem(
                name="Boiled Egg",
                local_name="ಬೇಯಿಸಿದ ಮೊಟ್ಟೆ",
                nutrient_category="proteins",
                food_group="proteins",
                is_local_affordable=True,
                benefits="High-quality protein and essential vitamins for muscle and brain growth.",
                serving_tip="Serve half or whole boiled egg during lunch.",
            ),
            FoodItem(
                name="Ripe Papaya",
                local_name="ಪಪ್ಪಾಯಿ (Pappayi)",
                nutrient_category="vitamins",
                food_group="veggies_fruits",
                is_local_affordable=True,
                benefits="Packed with Vitamin A for healthy eyes and strong immunity.",
                serving_tip="Serve fresh, soft cubes as an afternoon snack.",
            ),
            FoodItem(
                name="Spinach (Palak)",
                local_name="ಪಾಲಕ್ ಸೊಪ್ಪು",
                nutrient_category="minerals",
                food_group="veggies_fruits",
                is_local_affordable=True,
                benefits="Provides iron, folate, and fiber for healthy blood and digestion.",
                serving_tip="Chop finely and mix into dal, khichdi, or roti dough.",
            ),
            FoodItem(
                name="Curd & Milk",
                local_name="ಮೊಸರು ಮತ್ತು ಹಾಲು",
                nutrient_category="proteins",
                food_group="dairy_fats",
                is_local_affordable=True,
                benefits="Supplies calcium, protein, and gut-friendly probiotics.",
                serving_tip="Serve a small cup of fresh curd with lunch or warm milk in the morning.",
            ),
            FoodItem(
                name="Groundnut & Jaggery Chikki",
                local_name="ಕಡಲೆಕಾಯಿ ಮತ್ತು ಬೆಲ್ಲ",
                nutrient_category="fats",
                food_group="dairy_fats",
                is_local_affordable=True,
                benefits="Combines healthy fats, plant protein, and natural iron from jaggery.",
                serving_tip="Offer a small piece as an affordable evening energy snack.",
            ),
            FoodItem(
                name="Idli & Vegetable Sambar",
                local_name="ಇಡ್ಲಿ ಮತ್ತು ಸಾಂಬಾರ್",
                nutrient_category="carbohydrates",
                food_group="grains",
                is_local_affordable=True,
                benefits="Fermented steamed meal offering gentle carbohydrates and pulse protein.",
                serving_tip="Serve 2 mini idlis dipped in warm vegetable sambar.",
            ),
        ]
        db.add_all(foods)

    if db.query(WeeklyMealPlan).count() == 0:
        meals = [
            WeeklyMealPlan(day_of_week="Monday", meal_type="breakfast", meal_title="Ragi Malt with Milk & Banana", local_ingredients="Ragi flour, milk, jaggery, banana", nutrition_highlight="Calcium + Energy", is_affordable_local=True),
            WeeklyMealPlan(day_of_week="Monday", meal_type="lunch", meal_title="Moong Dal Khichdi with Palak & Ghee", local_ingredients="Rice, moong dal, palak, 1 tsp ghee", nutrition_highlight="Protein + Iron", is_affordable_local=True),
            WeeklyMealPlan(day_of_week="Monday", meal_type="snack", meal_title="Groundnut & Jaggery Chikki", local_ingredients="Roasted peanuts, jaggery", nutrition_highlight="Healthy Fats + Iron", is_affordable_local=True),
            WeeklyMealPlan(day_of_week="Tuesday", meal_type="breakfast", meal_title="Soft Idli with Vegetable Sambar", local_ingredients="Rice, urad dal, toor dal, carrot", nutrition_highlight="Fermented + Pulses", is_affordable_local=True),
            WeeklyMealPlan(day_of_week="Tuesday", meal_type="lunch", meal_title="Steamed Rice, Dal Rasam & Boiled Egg", local_ingredients="Rice, toor dal, tomato, egg", nutrition_highlight="High Protein", is_affordable_local=True),
            WeeklyMealPlan(day_of_week="Tuesday", meal_type="snack", meal_title="Fresh Papaya Cubes", local_ingredients="Ripe local papaya", nutrition_highlight="Vitamin A", is_affordable_local=True),
            WeeklyMealPlan(day_of_week="Wednesday", meal_type="breakfast", meal_title="Vegetable Poha with Peanuts", local_ingredients="Flattened rice, peanuts, peas, lemon", nutrition_highlight="Iron + Energy", is_affordable_local=True),
            WeeklyMealPlan(day_of_week="Wednesday", meal_type="lunch", meal_title="Wheat Roti, Mixed Veg Curry & Curd", local_ingredients="Whole wheat, pumpkin, beans, curd", nutrition_highlight="Fiber + Probiotics", is_affordable_local=True),
            WeeklyMealPlan(day_of_week="Wednesday", meal_type="snack", meal_title="Sprouted Green Gram Chaat", local_ingredients="Sprouted moong, grated carrot, lemon", nutrition_highlight="Plant Protein", is_affordable_local=True),
        ]
        db.add_all(meals)

    if db.query(AwarenessActivity).count() == 0:
        activities = [
            AwarenessActivity(
                activity_type="quiz",
                title="Protein Power Quiz",
                description="Help children identify body-building Indian foods.",
                target_group="Ages 3–6",
                content_json=json.dumps({
                    "question": "Which food helps build strong muscles and helps children grow taller?",
                    "options": ["Moong Dal & Boiled Eggs", "Sugary Candy", "Salty Chips", "Plain Soda"],
                    "correct_index": 0,
                    "explanation": "Moong dal and boiled eggs are rich in proteins, which are our body builders!"
                }),
                is_completed=True,
                scheduled_label="Quiz 1",
            ),
            AwarenessActivity(
                activity_type="quiz",
                title="Local Superfood Quiz",
                description="Learn about Karnataka's calcium-rich millet.",
                target_group="Ages 4–6",
                content_json=json.dumps({
                    "question": "Which local millet gives high calcium for strong bones?",
                    "options": ["Cola", "Ragi (Finger Millet)", "White Sugar", "Fried Noodles"],
                    "correct_index": 1,
                    "explanation": "Ragi is a local superfood packed with calcium and iron for growing children."
                }),
                is_completed=True,
                scheduled_label="Quiz 2",
            ),
            AwarenessActivity(
                activity_type="game",
                title="Healthy vs Unhealthy Food Sort",
                description="Sort everyday foods into healthy plates or occasional junk.",
                target_group="Ages 3–6",
                content_json=json.dumps([
                    {"name": "Ragi Malt with Milk", "is_healthy": True, "reason": "Rich in calcium and steady energy."},
                    {"name": "Packaged Potato Chips", "is_healthy": False, "reason": "Too much salt and oil without real nutrients."},
                    {"name": "Fresh Papaya Slices", "is_healthy": True, "reason": "Full of Vitamin A for bright eyes."}
                ]),
                is_completed=False,
                scheduled_label="Interactive Game",
            ),
            AwarenessActivity(
                activity_type="session",
                title="Morning Handwashing Song & Demo",
                description="20-second handwashing demonstration before mid-day meal.",
                target_group="Ages 3–6 (22 kids)",
                is_completed=True,
                scheduled_label="Today, 9:30 AM",
            ),
            AwarenessActivity(
                activity_type="session",
                title="Parent Awareness Meet (Ragi & Greens)",
                description="Bilingual session on affordable iron and calcium-rich meals.",
                target_group="Parents (14 attendees)",
                is_completed=False,
                scheduled_label="Tomorrow, 3:00 PM",
            ),
        ]
        db.add_all(activities)

    if db.query(ChildRecord).count() == 0:
        demo_children = [
            ChildRecord(
                child_code="NK-DEMO-101",
                display_name="Aarav (Sample)",
                age_years=4.0,
                height_cm=101.5,
                weight_kg=15.8,
                growth_note="Sample demo entry — active in morning play",
                attendance_status="Regular",
                awareness_milestone="Active Learner",
                is_demo=True,
            ),
            ChildRecord(
                child_code="NK-DEMO-102",
                display_name="Diya (Sample)",
                age_years=5.0,
                height_cm=108.0,
                weight_kg=17.5,
                growth_note="Sample demo entry — enjoys idli & sambar",
                attendance_status="Regular",
                awareness_milestone="Completed Plate Game",
                is_demo=True,
            ),
            ChildRecord(
                child_code="NK-DEMO-103",
                display_name="Rohan (Sample)",
                age_years=3.5,
                height_cm=96.0,
                weight_kg=14.2,
                growth_note="Sample demo entry — parent awareness session scheduled",
                attendance_status="Needs Follow-up",
                awareness_milestone="Parent Session Scheduled",
                is_demo=True,
            ),
        ]
        db.add_all(demo_children)

    if db.query(AnganwadiWorker).count() == 0:
        db.add(
            AnganwadiWorker(
                worker_code="AWW-DEMO-01",
                display_name="Lakshmi Devi (Sample Worker)",
                center_name="NutriKids Demo Anganwadi Center #1",
                language_preference="kn",
                is_demo=True,
            )
        )

    # Ensure Milk & Dairy items are present even on existing databases
    milk_foods = [
        FoodItem(
            name="Plain Warm Milk",
            local_name="ಬಿಸಿ ಹಾಲು (Bisi Haalu)",
            nutrient_category="minerals",
            food_group="dairy_fats",
            is_local_affordable=True,
            benefits="Rich in calcium, protein, and Vitamin B12 for strong bones, teeth, and growth. For lactose intolerance, use curd or fortified soy milk.",
            serving_tip="Serve 1 small cup (150 ml) in the morning or evening for ages 3–6.",
        ),
        FoodItem(
            name="Ragi Milk",
            local_name="ರಾಗಿ ಹಾಲು (Ragi Haalu)",
            nutrient_category="carbohydrates",
            food_group="dairy_fats",
            is_local_affordable=True,
            benefits="Combines ragi's calcium and iron with milk's protein and Vitamin B12 for steady energy.",
            serving_tip="Cook ragi flour with water, then mix with warm milk and a little jaggery.",
        ),
        FoodItem(
            name="Milk Porridge (Dalia)",
            local_name="ಹಾಲಿನ ಗಂಜಿ",
            nutrient_category="proteins",
            food_group="dairy_fats",
            is_local_affordable=True,
            benefits="Gentle, filling meal providing calcium, protein, Vitamin B12, and whole-grain fiber.",
            serving_tip="Ideal for breakfast or light dinner for children aged 3–6.",
        ),
    ]
    for mf in milk_foods:
        if not db.query(FoodItem).filter(FoodItem.name == mf.name).first():
            db.add(mf)

    # Ensure Thursday, Friday, and Saturday meal plans are seeded
    extra_meals = [
        WeeklyMealPlan(day_of_week="Thursday", meal_type="breakfast", meal_title="Rava Upma with Carrot & Peas", local_ingredients="Rava, carrot, green peas, curry leaves", nutrition_highlight="Vitamins + Energy", is_affordable_local=True),
        WeeklyMealPlan(day_of_week="Thursday", meal_type="lunch", meal_title="Ragi Mudde / Rice with Drumstick Sambar", local_ingredients="Ragi, rice, drumstick, toor dal", nutrition_highlight="Calcium + Vitamins", is_affordable_local=True),
        WeeklyMealPlan(day_of_week="Thursday", meal_type="snack", meal_title="Guava Slices & Plain Warm Milk", local_ingredients="Fresh guava, warm milk", nutrition_highlight="Vitamin C + Calcium", is_affordable_local=True),
        WeeklyMealPlan(day_of_week="Friday", meal_type="breakfast", meal_title="Milk Porridge (Sweet Dalia)", local_ingredients="Broken wheat, warm milk, jaggery", nutrition_highlight="Calcium + Fiber", is_affordable_local=True),
        WeeklyMealPlan(day_of_week="Friday", meal_type="lunch", meal_title="Rice, Chana Dal & Pumpkin Sabzi", local_ingredients="Rice, chana dal, pumpkin, spices", nutrition_highlight="Protein + Vitamin A", is_affordable_local=True),
        WeeklyMealPlan(day_of_week="Friday", meal_type="snack", meal_title="Boiled Sweet Potato (Genasu)", local_ingredients="Sweet potato, pinch of salt", nutrition_highlight="Natural Energy", is_affordable_local=True),
        WeeklyMealPlan(day_of_week="Saturday", meal_type="breakfast", meal_title="Moong Dal Chilla (Savory Pancake)", local_ingredients="Moong dal, spinach, cumin", nutrition_highlight="Protein Rich", is_affordable_local=True),
        WeeklyMealPlan(day_of_week="Saturday", meal_type="lunch", meal_title="Vegetable Pulao with Curd Raita", local_ingredients="Rice, carrot, beans, fresh curd", nutrition_highlight="Balanced Meal", is_affordable_local=True),
        WeeklyMealPlan(day_of_week="Saturday", meal_type="snack", meal_title="Banana & Ragi Milk", local_ingredients="Ripe banana, ragi flour, milk", nutrition_highlight="Calcium + B12", is_affordable_local=True),
    ]
    for em in extra_meals:
        exists = (
            db.query(WeeklyMealPlan)
            .filter(WeeklyMealPlan.day_of_week == em.day_of_week, WeeklyMealPlan.meal_type == em.meal_type)
            .first()
        )
        if not exists:
            db.add(em)

    db.commit()
