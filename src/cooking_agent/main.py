
from cooking_agent.recipe.recipe_manager import RecipeManager
from cooking_agent.translation.translator import RecipeTranslator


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


# Load the original recipe
recipe_manager = RecipeManager(recipe)

# Initialize translator
translator = RecipeTranslator()

# Translate the recipe into Marathi
translated_steps = translator.translate_steps(
    steps=recipe_manager.get_all_steps(),
    source_language="hi-IN",
    target_language="mr-IN"
)


print("\nOriginal Recipe:")
for i, step in enumerate(recipe_manager.get_all_steps(), start=1):
    print(f"Step {i}: {step}")


print("\nMarathi Translation:")
for i, step in enumerate(translated_steps, start=1):
    print(f"Step {i}: {step}")
