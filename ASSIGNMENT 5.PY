import math

def darcys_law(permeability, thickness, pressure_diff, viscosity, drainage_radius, wellbore_radius, formation_volume_factor):
    try:
        if any(x <= 0 for x in [permeability, thickness, pressure_diff, viscosity, drainage_radius, wellbore_radius, formation_volume_factor]):
            raise ValueError("All inputs must be positive numbers")
        return (0.00708 * permeability * thickness * pressure_diff) / \
               (viscosity * formation_volume_factor * math.log(drainage_radius / wellbore_radius))
    except ZeroDivisionError:
        raise ValueError("Viscosity and formation volume factor cannot be zero")
    except Exception as e:
        raise RuntimeError(f"Error in Darcy's Law calculation: {str(e)}")

def material_balance(initial_pressure, current_pressure, initial_oil, produced_oil, compressibility, water_influx, production_ratio):
    try:
        pressure_diff = initial_pressure - current_pressure
        return (initial_oil * compressibility * pressure_diff) + water_influx - (produced_oil * production_ratio)
    except Exception as e:
        raise RuntimeError(f"Error in Material Balance calculation: {str(e)}")

def vogels_ipr(reservoir_pressure, current_pressure, max_flow_rate):
    try:
        if reservoir_pressure == 0:
            raise ValueError("Reservoir pressure cannot be zero")
        ratio = current_pressure / reservoir_pressure
        return max_flow_rate * (1 - 0.2 * ratio - 0.8 * ratio**2)
    except Exception as e:
        raise RuntimeError(f"Error in Vogel's IPR calculation: {str(e)}")

def backpressure_equation(reservoir_pressure, bottomhole_pressure, coefficient, exponent):
    try:
        return coefficient * (reservoir_pressure*2 - bottomhole_pressure2)*exponent
    except Exception as e:
        raise RuntimeError(f"Error in Backpressure Equation calculation: {str(e)}")

def decline_curve(initial_rate, decline_rate, time):
    try:
        return initial_rate * math.exp(-decline_rate * time)
    except Exception as e:
        raise RuntimeError(f"Error in Decline Curve calculation: {str(e)}")

def hydrostatic_pressure(density, true_vertical_depth):
    try:
        return 0.052 * density * true_vertical_depth
    except Exception as e:
        raise RuntimeError(f"Error in Hydrostatic Pressure calculation: {str(e)}")

# Example usage
if _name_ == "_main_":
    try:
        print(f"Darcy's Law: {darcys_law(100, 50, 1000, 2, 1000, 0.5, 1.2):.2f}")
        print(f"Material Balance: {material_balance(5000, 3000, 1000000, 100000, 0.00001, 50000, 1.5):.2f}")
        print(f"Vogel's IPR: {vogels_ipr(3000, 1500, 5000):.2f}")
        print(f"Backpressure Equation: {backpressure_equation(2500, 1500, 0.0001, 0.8):.2f}")
        print(f"Decline Curve: {decline_curve(1000, 0.1, 365):.2f}")
        print(f"Hydrostatic Pressure: {hydrostatic_pressure(10, 10000):.2f}")
    except Exception as e:
        print(f"Calculation error: {str(e)}")