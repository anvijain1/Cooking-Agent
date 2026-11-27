
class RecipeManager:

    def __init__(self, recipe):

        if not isinstance(recipe, dict):
            raise TypeError("Recipe must be a dictionary")

        if not recipe.get("name"):
            raise ValueError("Recipe name is required")

        steps = recipe.get("steps")

        if not isinstance(steps, list) or not steps:
            raise ValueError("Recipe must contain at least one step")

        if not all(isinstance(step, str) and step.strip() for step in steps):
            raise ValueError("Every recipe step must be non-empty text")

        self.recipe = recipe
        self.steps = recipe["steps"]

    # Return recipe name
    def get_recipe_name(self):
        return self.recipe["name"]

    # Return total number of steps
    def get_total_steps(self):
        return len(self.steps)

    # Retrieve a particular step
    def get_step(self, step_number):

        if not isinstance(step_number, int) or isinstance(step_number, bool):
            raise TypeError("Step number must be an integer")

        if step_number < 1 or step_number > len(self.steps):
            raise IndexError("Invalid step number")

        return self.steps[step_number - 1]

    # Return all recipe steps
    def get_all_steps(self):
        return self.steps.copy()

    # Return complete recipe
    def get_recipe(self):
        return self.recipe.copy()
