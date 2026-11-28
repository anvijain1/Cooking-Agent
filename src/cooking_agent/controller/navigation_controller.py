
class NavigationController:

    def __init__(
        self,
        recipe_manager,
        state_manager,
        instruction_steps=None
    ):
        self.recipe_manager = recipe_manager
        self.state_manager = state_manager

        # Use translated instructions if provided.
        self.instruction_steps = (
            instruction_steps
            if instruction_steps is not None
            else recipe_manager.get_all_steps()
        )

        if len(self.instruction_steps) != self.state_manager.total_steps:
            raise ValueError(
                "Instruction count must match the recipe's total steps"
            )

    def start_recipe(self):
        self.state_manager.start()
        return self._get_step_response()

    def next_step(self, count=1):
        self._validate_count(count)

        current = self.state_manager.current_step

        if current == self.state_manager.total_steps:
            self.state_manager.complete()
            return {
                "message": "Recipe completed!",
                "status": "completed",
                "current_step": current
            }

        target = min(
            current + count,
            self.state_manager.total_steps
        )

        self.state_manager.set_current_step(target)
        return self._get_step_response()

    def previous_step(self, count=1):
        self._validate_count(count)

        current = self.state_manager.current_step
        target = max(1, current - count)

        self.state_manager.set_current_step(target)

        # Reopen the recipe if it was completed.
        if self.state_manager.status == "completed":
            self.state_manager.status = "playing"

        return self._get_step_response()

    def repeat_step(self):
        return self._get_step_response()

    def pause_recipe(self):
        self.state_manager.pause()

        return {
            "message": "Recipe paused",
            "status": self.state_manager.status,
            "current_step": self.state_manager.current_step
        }

    def resume_recipe(self):
        self.state_manager.resume()

        return {
            "message": "Recipe resumed",
            "status": self.state_manager.status,
            "current_step": self.state_manager.current_step
        }

    def _get_step_response(self):
        current = self.state_manager.current_step

        return {
            "step_number": current,
            "total_steps": self.state_manager.total_steps,
            "instruction": self.instruction_steps[current - 1],
            "status": self.state_manager.status,
            "language": self.state_manager.language
        }

    @staticmethod
    def _validate_count(count):
        if not isinstance(count, int) or isinstance(count, bool):
            raise TypeError("Step count must be an integer")

        if count < 1:
            raise ValueError("Step count must be positive")
