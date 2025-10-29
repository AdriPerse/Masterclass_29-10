import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Define the 2x2 environment
environment = {
    "Zone A": "Secure",
    "Zone B": "Intruder",   # Start with intruder here
    "Zone C": "Secure",
    "Zone D": "Secure"
}

# Mapping for grid positions
zone_positions = {
    "Zone A": (0, 1),  # Top-left
    "Zone B": (1, 1),  # Top-right
    "Zone C": (0, 0),  # Bottom-left
    "Zone D": (1, 0)   # Bottom-right
}

zones = list(environment.keys())  
agent_index = 0  
current_step = 0
max_steps = 8

# Reflex Agent Function
def reflex_agent(state):
    if state == "Intruder":
        return "Alert"
    else:
        return "Patrol"

#  Function to Draw the Grid
def draw_environment(env, agent_pos, step, action=""):
    plt.clf()  # Clear the current figure
    ax = plt.gca()
    ax.set_xlim(0, 2) 
    ax.set_ylim(0, 2) 
    ax.set_xticks([])
    ax.set_yticks([]) 
    ax.set_title(f"Step {step}/{max_steps} — Guard in {zones[agent_pos]} — Action: {action}\nPress SPACE for next step, Q to quit")

    for zone, pos in zone_positions.items():  
        x, y = pos
        color = 'red' if env[zone] == "Intruder" else 'green'  
        rect = patches.Rectangle((x, y), 1, 1, facecolor=color, edgecolor='black') 
        ax.add_patch(rect)
        ax.text(x + 0.5, y + 0.5, zone, ha='center', va='center', color='white', fontsize=12, weight='bold')

    # Draw security guard agent
    agent_x, agent_y = zone_positions[zones[agent_pos]]
    agent_patch = patches.Circle((agent_x + 0.5, agent_y + 0.5), 0.1, color='blue')
    ax.add_patch(agent_patch)

    plt.draw()

def on_key(event):
    global current_step, agent_index
    
    if event.key == 'q':
        plt.close()
        print("❌ Security patrol stopped")
        return
    
    if event.key == ' ' and current_step < max_steps:  # Space bar
        current_zone = zones[agent_index] 
        state = environment[current_zone] 
        action = reflex_agent(state) 

        if action == "Alert":
            environment[current_zone] = "Secure"  # Guard secures the zone
        else:
            agent_index = (agent_index + 1) % len(zones)
        
        current_step += 1
        draw_environment(environment, agent_index, current_step, action)
        
        if current_step >= max_steps:
            plt.title(f"✅ Patrol complete! All zones secure. Press Q to quit")
            print("✅ Patrol complete! All zones secure.")

# Initialize plot
fig = plt.figure(figsize=(8, 8))
fig.canvas.mpl_connect('key_press_event', on_key)

# Draw initial state
draw_environment(environment, agent_index, current_step, "Start Patrol")
plt.show()