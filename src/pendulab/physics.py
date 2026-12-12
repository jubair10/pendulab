import numpy as np



def get_alpha(theta: float, g: float, L: float) -> float:
    alpha_ = -(g/L) * np.sin(theta)
    return alpha_

def reset_physics(settings) -> None:
    
    settings["theta"] = np.radians(settings["theta0_deg"])
    settings["omega"] = 0.0
    settings["alpha"] = get_alpha(settings["theta"], settings["g"], settings["L"])
    settings["position"] = np.array([0.0, 0.0])
    settings["velocity"] = np.array([0.0, 0.0])


def update_physics(dt: float, settings: dict) -> dict:

    settings["theta"] += settings["omega"] * dt + 0.5 * settings["alpha"] * dt**2

    prev_alpha = settings["alpha"]
    new_alpha = get_alpha(settings["theta"], settings["g"], settings["L"])
    settings["omega"] = (new_alpha + prev_alpha) * 0.5 * dt + settings["omega"]
    settings["alpha"] = new_alpha

    
    settings["velocity"] = np.array([settings["L"]*settings["omega"] * np.cos(settings["theta"]), settings["L"]*settings["omega"] * np.sin(settings["theta"])])

    settings["position"] = np.array([settings["L"] * np.sin(settings["theta"]), -settings["L"] * np.cos(settings["theta"])])

    settings["E_k"] = 0.5 * settings["m"] * settings["L"]**2 * settings["omega"]**2
    settings["E_p"] = settings["m"] * settings["g"] * (settings["L"] + settings["position"][1])

    settings["E_total"] = settings["E_k"] + settings["E_p"]
    
    return settings




# reset_physics()
# for _ in range(120 * 100):
#     update_physics(1 / 120)
# print(settings["theta"])