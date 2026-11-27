
from cooking_agent.recipe.recipe_manager import RecipeManager
from cooking_agent.controller.state_manager import RecipeStateManager
from cooking_agent.controller.navigation_controller import NavigationController


# Recipe data
recipe = {
    "name": "Paneer Butter Masala",
    "language": "hi-IN",
    "steps": [
        "प्याज को बारीक काट लें।",
        "कढ़ाई में तेल गर्म करें।",
        "टमाटर डालकर पकाएं।",
        "मसाले डालें।",
        "पनीर डालकर अच्छी तरह मिलाएं।"
    ]
}


# Initialize components
recipe_manager = RecipeManager(recipe)

state_manager = RecipeStateManager(
    total_steps=recipe_manager.get_total_steps(),
    language="hi-IN"
)

navigation = NavigationController(
    recipe_manager,
    state_manager
)


# Test navigation commands
print("\n--- START RECIPE ---")
print(navigation.start_recipe())

print("\n--- NEXT STEP ---")
print(navigation.next_step())

print("\n--- NEXT 2 STEPS ---")
print(navigation.next_step(2))

print("\n--- REPEAT CURRENT STEP ---")
print(navigation.repeat_step())

print("\n--- PREVIOUS STEP ---")
print(navigation.previous_step())

print("\n--- PAUSE RECIPE ---")
print(navigation.pause_recipe())

print("\n--- RESUME RECIPE ---")
print(navigation.resume_recipe())

print("\n--- MOVE TO FINAL STEP ---")
print(navigation.next_step(10))

print("\n--- COMPLETE RECIPE ---")
print(navigation.next_step())
