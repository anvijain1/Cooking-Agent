
from cooking_agent.controller.state_manager import RecipeStateManager

state = RecipeStateManager(
    total_steps=5,
    language="hi-IN"
)

print("Initial State:")
print(state.get_state())

print("\nStarting Recipe...")
state.start()
print(state.get_state())

print("\nPausing Recipe...")
state.pause()
print(state.get_state())

print("\nResuming Recipe...")
state.resume()
print(state.get_state())

print("\nMoving to Step 3...")
state.set_current_step(3)
print(state.get_state())

print("\nChanging Language to Marathi...")
state.change_language("mr-IN")
print(state.get_state())

print("\nCompleting Recipe...")
state.complete()
print(state.get_state())
