
from cooking_agent.recipe.recipe_manager import RecipeManager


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


manager = RecipeManager(recipe)

print("Recipe:", manager.get_recipe_name())

print("\nTotal Steps:", manager.get_total_steps())

print("\nIndividual Step:")
print(manager.get_step(2))

print("\nAll Steps:")

for i, step in enumerate(manager.get_all_steps(), start=1):
    print(f"Step {i}: {step}")
