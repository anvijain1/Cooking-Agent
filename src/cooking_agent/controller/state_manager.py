
class RecipeStateManager:

    VALID_STATUSES = {"idle", "playing", "paused", "completed"}

    def __init__(self, total_steps, language="hi-IN"):

        if not isinstance(total_steps, int) or isinstance(total_steps, bool):
            raise TypeError("Total steps must be an integer")

        if total_steps < 1:
            raise ValueError("Recipe must have at least one step")

        self.total_steps = total_steps
        self.current_step = 1
        self.status = "idle"
        self.language = language

    def start(self):
        if self.status == "completed":
            raise RuntimeError("This recipe is already completed")

        self.status = "playing"

    def pause(self):
        if self.status == "playing":
            self.status = "paused"

    def resume(self):
        if self.status == "paused":
            self.status = "playing"

    def set_current_step(self, step_number):

        if not isinstance(step_number, int) or isinstance(step_number, bool):
            raise TypeError("Step number must be an integer")

        if step_number < 1 or step_number > self.total_steps:
            raise IndexError("Invalid step number")

        self.current_step = step_number

    def change_language(self, language):

        if not isinstance(language, str) or not language.strip():
            raise ValueError("Language must be a non-empty string")

        self.language = language

    def complete(self):
        self.status = "completed"

    def get_state(self):
        return {
            "current_step": self.current_step,
            "total_steps": self.total_steps,
            "status": self.status,
            "language": self.language
        }
