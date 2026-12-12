import numpy as np


settings = {
    "M": 0,
    "m": 10.0,
    "L": 5,
    "rod_L": 5,
    "g": 9.81,
    "position": np.array([0.0, 0.0]),
    "velocity": np.array([0.0, 0.0]),
    "theta": 0,
    "theta0_deg": 45.0,
    "alpha": 0,
    "omega": 0.0,
}


def get_alpha(theta: float) -> float:
    alpha_ = -(settings["g"]/settings["L"]) * np.sin(theta)
    return alpha_

def reset_physics() -> None:
    global settings
    
    settings["theta"] = np.radians(settings["theta0_deg"])
    settings["omega"] = 0.0
    settings["alpha"] = get_alpha(settings["theta"])
    settings["position"] = np.array([0.0, 0.0])
    settings["velocity"] = np.array([0.0, 0.0])


def update_physics(dt: float) -> None:
    global settings 

    settings["theta"] += settings["omega"] * dt + 0.5 * settings["alpha"] * dt**2

    prev_alpha = settings["alpha"]
    new_alpha = get_alpha(settings["theta"])
    settings["omega"] = (new_alpha + prev_alpha) * 0.5 * dt + settings["omega"]
    settings["alpha"] = new_alpha


def get_position_velocity() -> tuple[np.ndarray, np.ndarray]:
    global settings

    velocity = np.array([settings["L"]*settings["omega"] * np.cos(settings["theta"]), settings["L"]*settings["omega"] * np.sin(settings["theta"])])

    position = np.array([settings["L"] * np.sin(settings["theta"]), -settings["L"] * np.cos(settings["theta"])])

    return position, velocity



# reset_physics()
# for _ in range(120 * 100):
#     update_physics(1 / 120)
# print(settings["theta"])