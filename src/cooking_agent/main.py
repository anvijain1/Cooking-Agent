
from cooking_agent.recipe.recipe_manager import RecipeManager
from cooking_agent.controller.state_manager import RecipeStateManager
from cooking_agent.controller.navigation_controller import NavigationController
from cooking_agent.translation.translator import RecipeTranslator


# Original recipe in English
recipe = {
    "name": "Aloo Ki Sabzi",
    "language": "en-IN",
    "steps": [
        "Wash the potatoes thoroughly and peel them.",
        "Cut the potatoes into small pieces.",
        "Heat water in a pot and boil the potatoes.",
        "Heat two tablespoons of oil in a pan.",
        "Add cumin seeds and roast for a few seconds.",
        "Add finely chopped onions and cook until golden brown.",
        "Add ginger-garlic paste and spices. Mix well.",
        "Add chopped tomatoes and cook on low heat until soft.",
        "Add the boiled potatoes and mix well with the spices.",
        "Add a little water and let the curry simmer for five minutes."
    ]
}


# 1. Load the original recipe
recipe_manager = RecipeManager(recipe)

# 2. Select target language
target_language = "hi-IN"

# 3. Translate the recipe
translator = RecipeTranslator()

translated_steps = translator.translate_steps(
    steps=recipe_manager.get_all_steps(),
    source_language="en-IN",
    target_language=target_language
)

# 4. Initialize state manager
state_manager = RecipeStateManager(
    total_steps=recipe_manager.get_total_steps(),
    language=target_language
)

# 5. Connect navigation with translated instructions
navigation = NavigationController(
    recipe_manager=recipe_manager,
    state_manager=state_manager,
    instruction_steps=translated_steps
)


# 6. Test navigation
print("\n========== START RECIPE ==========")
print(navigation.start_recipe())

print("\n========== NEXT STEP ==========")
print(navigation.next_step())

print("\n========== NEXT 2 STEPS ==========")
print(navigation.next_step(2))

print("\n========== REPEAT CURRENT STEP ==========")
print(navigation.repeat_step())

print("\n========== PREVIOUS STEP ==========")
print(navigation.previous_step())

print("\n========== PAUSE RECIPE ==========")
print(navigation.pause_recipe())

print("\n========== RESUME RECIPE ==========")
print(navigation.resume_recipe())
