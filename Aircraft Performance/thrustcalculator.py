#!python3

import dragpolar


"""Your class should calculate:
1. Aspect ratio.
2. Induced drag factor (k).
3. Required lift coefficient (C_L) at each airspeed.
4. Total drag coefficient (C_D) at each airspeed.
5. Dynamic pressure (q) at each airspeed.
6. Parasite drag force.
7. Induced drag force.
8. Total thrust required."""

class ThrustRequiredCalculator():
    def __init__(self, rho, velocities, wing_area, wingspan, parasite_drag_coeff, oswald_efficiency, weight) -> None:
        self.p = rho
        self.velocity = velocities
        self.S = wing_area
        self.b = wingspan
        self.cd0 = parasite_drag_coeff
        self.e = oswald_efficiency
        self.weight = weight
        self.results = {
            "Velocity":{
                "value": self.velocity,
                "units": "m/s"
            },
            "Required Coefficient of Lift": {
                "value": [],
                "units": ""
            },
            "Dynamic Pressure": {
                "value": [],
                "units": "Pa"
            },
            "Parasitic Drag Force": {
                "value": [],
                "units": "N"
            },
            "Induced Drag Force": {
                "value": [],
                "units": "N"
            },
            "Total Thrust Required": {
                "value": [],
                "units": "N"
            }
        }

    def calculate_required_lift_coefficient(self):
        """Cl = (2*W)/(p*(v**2)*S) """
        self.results["Required Coefficient of Lift"]["value"] = []
        for i in range(len(self.velocity)):
            cl = (2 * self.weight) / (self.p * (self.velocity[i]**2) * self.S)
            self.results["Required Coefficient of Lift"]["value"].append(cl)
        return self.results["Required Coefficient of Lift"]["value"]
    
    def calculate_dynamic_pressure(self):
        """ q = .5 * p * v**2 """
        self.results["Dynamic Pressure"]["value"] = []
        self.results["Dynamic Pressure"]["value"] = [.5 * self.p * (velocity**2) for velocity in self.velocity]
        return self.results["Dynamic Pressure"]["value"]
    
    def calculate_parasitic_drag_force(self):
        """ D0 = qSCd0 """
        self.results["Parasitic Drag Force"]["value"] = []
        self.results["Parasitic Drag Force"]["value"] = [dynamic_pressure * self.S * self.cd0 for dynamic_pressure in self.calculate_dynamic_pressure()]
        return self.results["Parasitic Drag Force"]["value"]
    
    def calculate_induced_drag_force(self, k):
        """Di = qSkCl**2"""
        self.calculate_dynamic_pressure()
        self.calculate_required_lift_coefficient()
        self.results["Induced Drag Force"]["value"] = []
        for i in range(len(self.velocity)):
            induced_drag_force = self.results["Dynamic Pressure"]["value"][i] * self.S * k * (self.results["Required Coefficient of Lift"]["value"][i]**2)
            self.results["Induced Drag Force"]["value"].append(induced_drag_force)
        return self.results["Induced Drag Force"]["value"]
        
    def calculate_total_thrust_required(self,k):
        total = [sum(i) for i in zip(self.calculate_induced_drag_force(k), self.calculate_parasitic_drag_force())]
        self.results["Total Thrust Required"]["value"] = total
        return total

    def print_results(self):
        headers = [
        f"{key} ({data['units']})"
        for key, data in self.results.items()
    ]

        rows = zip(*[
            data["value"]
            for data in self.results.values()
        ])

        column_widths = [
            max(len(header), 14)
            for header in headers
        ]

        print(" | ".join(
            header.ljust(width)
            for header, width in zip(headers, column_widths)
        ))

        print("-+-".join(
            "-" * width for width in column_widths
        ))

        for row in rows:
            print(" | ".join(
                f"{value:.3f}".ljust(width)
                if isinstance(value, (int, float))
                else str(value).ljust(width)
                for value, width in zip(row, column_widths)
            ))



"""Aircraft weight	11,000	N
Wing area	16.5	m²
Wingspan	10.9	m
Zero-lift drag coefficient	0.025	—
Oswald efficiency	0.80	—
Air density	1.225	kg/m³"""

def main(): 
    weight = 11000 # W 
    wing_area = 16.5 #S
    wingspan = 10.9 #b
    parasite_drag_coeff = 0.025 #CD0
    oswald_efficiency = 0.80 #e
    velocities = [40, 50, 60, 70, 80, 90, 100, 120, 140, 160]
    air_density = 1.225 #p 
    thrust_calculator = ThrustRequiredCalculator(air_density, velocities, wing_area,wingspan, parasite_drag_coeff, oswald_efficiency, weight)
    required_coeff_lift = thrust_calculator.calculate_required_lift_coefficient()
    drag_polar_calaculator = dragpolar.DragPolarCalculator(wing_area, wingspan, parasite_drag_coeff, oswald_efficiency,required_coeff_lift)
    k = drag_polar_calaculator.calculate_induced_drag_factor()
    total_drag_coeff = drag_polar_calaculator.calculate_total_drag()
    thrust_calculator.results["Total Drag Coefficient"] = {
        "value": total_drag_coeff,
        "units": ""
    }
    drag_polar_calaculator.print_results()
    # thrust_calculator.calculate_dynamic_pressure()
    # thrust_calculator.calculate_parasitic_drag_force()
    thrust_calculator.calculate_total_thrust_required(k)
    thrust_calculator.print_results()


if __name__ == "__main__":
    main()
