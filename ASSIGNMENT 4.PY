import math

class Formula:
    """Base class for all formulas"""
    def calculate(self):
        raise NotImplementedError("Subclasses must implement this method")

class DarcysLaw(Formula):
    """Darcy's Law for radial flow of oil"""
    def _init_(self, permeability, thickness, pressure_diff, viscosity, drainage_radius, wellbore_radius, formation_volume_factor):
        self._validate_inputs(permeability, thickness, pressure_diff, viscosity, drainage_radius, wellbore_radius, formation_volume_factor)
        self.permeability = permeability  # md
        self.thickness = thickness        # ft
        self.pressure_diff = pressure_diff # psi
        self.viscosity = viscosity         # cp
        self.drainage_radius = drainage_radius  # ft
        self.wellbore_radius = wellbore_radius  # ft
        self.formation_volume_factor = formation_volume_factor  # rb/stb

    def _validate_inputs(self, *inputs):
        for input_val in inputs:
            if input_val <= 0:
                raise ValueError("All inputs must be positive numbers")

    def calculate(self):
        try:
            flow_rate = (0.00708 * self.permeability * self.thickness * self.pressure_diff) / \
                       (self.viscosity * self.formation_volume_factor * 
                        math.log(self.drainage_radius / self.wellbore_radius))
            return flow_rate
        except ZeroDivisionError:
            raise ValueError("Viscosity and formation volume factor cannot be zero")
        except Exception as e:
            raise RuntimeError(f"Error in Darcy's Law calculation: {str(e)}")

class MaterialBalance(Formula):
    """Material Balance Equation for oil reservoirs"""
    def _init_(self, initial_pressure, current_pressure, initial_oil, produced_oil, compressibility, water_influx, production_ratio):
        self.initial_pressure = initial_pressure
        self.current_pressure = current_pressure
        self.initial_oil = initial_oil
        self.produced_oil = produced_oil
        self.compressibility = compressibility
        self.water_influx = water_influx
        self.production_ratio = production_ratio

    def calculate(self):
        try:
            pressure_diff = self.initial_pressure - self.current_pressure
            return (self.initial_oil * self.compressibility * pressure_diff) + \
                   self.water_influx - (self.produced_oil * self.production_ratio)
        except Exception as e:
            raise RuntimeError(f"Error in Material Balance calculation: {str(e)}")

class VogelsIPR(Formula):
    """Vogel's Inflow Performance Relationship"""
    def _init_(self, reservoir_pressure, current_pressure, max_flow_rate):
        self.reservoir_pressure = reservoir_pressure
        self.current_pressure = current_pressure
        self.max_flow_rate = max_flow_rate

    def calculate(self):
        try:
            ratio = self.current_pressure / self.reservoir_pressure
            return self.max_flow_rate * (1 - 0.2 * ratio - 0.8 * ratio**2)
        except ZeroDivisionError:
            raise ValueError("Reservoir pressure cannot be zero")
        except Exception as e:
            raise RuntimeError(f"Error in Vogel's IPR calculation: {str(e)}")

class BackpressureEquation(Formula):
    """Gas Backpressure Equation"""
    def _init_(self, reservoir_pressure, bottomhole_pressure, coefficient, exponent):
        self.reservoir_pressure = reservoir_pressure
        self.bottomhole_pressure = bottomhole_pressure
        self.coefficient = coefficient
        self.exponent = exponent

    def calculate(self):
        try:
            return self.coefficient * (self.reservoir_pressure*2 - self.bottomhole_pressure2)*self.exponent
        except Exception as e:
            raise RuntimeError(f"Error in Backpressure Equation calculation: {str(e)}")

class DeclineCurve(Formula):
    """Exponential Decline Curve Analysis"""
    def _init_(self, initial_rate, decline_rate, time):
        self.initial_rate = initial_rate
        self.decline_rate = decline_rate
        self.time = time

    def calculate(self):
        try:
            return self.initial_rate * math.exp(-self.decline_rate * self.time)
        except Exception as e:
            raise RuntimeError(f"Error in Decline Curve calculation: {str(e)}")

class HydrostaticPressure(Formula):
    """Hydrostatic Pressure in a Wellbore"""
    def _init_(self, density, true_vertical_depth):
        self.density = density  # ppg
        self.true_vertical_depth = true_vertical_depth  # ft

    def calculate(self):
        try:
            return 0.052 * self.density * self.true_vertical_depth
        except Exception as e:
            raise RuntimeError(f"Error in Hydrostatic Pressure calculation: {str(e)}")

# Example usage
if _name_ == "_main_":
    formulas = [
        DarcysLaw(100, 50, 1000, 2, 1000, 0.5, 1.2),
        MaterialBalance(5000, 3000, 1000000, 100000, 0.00001, 50000, 1.5),
        VogelsIPR(3000, 1500, 5000),
        BackpressureEquation(2500, 1500, 0.0001, 0.8),
        DeclineCurve(1000, 0.1, 365),
        HydrostaticPressure(10, 10000)
    ]

    for formula in formulas:
        try:
            result = formula.calculate()
            print(f"{formula._class.name_}: {result:.2f}")
        except Exception as e:
            print(f"Error in {formula._class.name_}: {str(e)}")