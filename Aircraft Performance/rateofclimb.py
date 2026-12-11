#!python3 
import thrustcalculator
import dragpolar
import matplotlib.pyplot as plt 


"""
Thrust available ((T_A))
Thrust required ((T_R)
Excess thrust
Excess power
Rate of climb (ROC)"""

"""Aircraft weight	11,000 N
Wing area	16.5 m²
Wingspan	10.9 m
Air density	1.225 kg/m³
Zero-lift drag coefficient	0.025
Oswald efficiency	0.80
Thrust available	5,000 N"""

class RateOfClimbCalculator():
    def __init__(self, thrust_available, required_thrust, velocities, weight) -> None:
        self.thrust_available = thrust_available
        self.required_thrust = required_thrust
        self.velocities = velocities
        self.weight = weight 
        self.results = {
            "Weight": {
                "value": self.weight,
                "units": "N"
            },
            "Velocity": {
                "value": self.velocities,
                "units": "m/s"
            },
            "Thrust Available": {
                "value": self.thrust_available,
                "units": "N"
            },
            "Thrust Required": {
                "value": self.required_thrust,
                "units": "N"
            },
            "Excess Thrust": {
                "value": [],
                "units": "N"
            },
            "Excess Power": {
                "value": [],
                "units": "W"
            },
            "Rate of Climb": {
                "value": [],
                "units": "m/s"
            }
        }
        if len(self.required_thrust) != len(self.velocities):
            raise ValueError("Required thrust and velocity lists must have equal lengths.")

    def calc_excess_thrust(self):
        # self.excess_thrust = [self.thrust_available - self.required_thrust[i] for i in range(len(self.required_thrust))]
        self.excess_thrust = [
            self.thrust_available - required_thrust for required_thrust in self.required_thrust
        ]
        self.results["Excess Thrust"]["value"] = self.excess_thrust
        return self.excess_thrust

    def calc_excess_power(self):
        excess_thrust = self.calc_excess_thrust()
        # self.excess_power = [excess_thrust[i] * self.velocities[i] for i in range(len(self.velocities))]
        self.excess_power = [
            thrust * velocity for thrust, velocity in zip(excess_thrust, self.velocities)
        ]
        self.results["Excess Power"]["value"] = self.excess_power
        return self.excess_power
    
    def calc_rate_of_climb(self):
        excess_power = self.calc_excess_power()
        self.rate_of_climb = [excess_power[i] / self.weight for i in range(len(excess_power))]
        self.results["Rate of Climb"]["value"] = self.rate_of_climb
        return self.rate_of_climb
    
    def print_results(self):
        print_data = []
        for data in self.results.values():
            if isinstance(data["value"], list):
                print_data.append(data["value"])
            else:
                print_data.append([data["value"]] * len(self.velocities))
        rows = zip(*print_data)

        headers = [
        f"{key} ({data['units']})"
        for key, data in self.results.items()
    ]

        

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



def main():
    weight = 11000
    wing_area = 16.5
    wingspan = 10.9
    air_density = 1.225
    zero_lift_drag_coeff = 0.025
    oswald_effiency = 0.80
    thrust_available = 5000
    velocities = [40, 50, 60, 70, 80, 90, 100, 120, 140, 160]
    thrust_calculator = thrustcalculator.ThrustRequiredCalculator(air_density, velocities, wing_area, wingspan, zero_lift_drag_coeff, oswald_effiency, weight)
    required_lift_coef = thrust_calculator.calculate_required_lift_coefficient()
    drag_polar_calculator = dragpolar.DragPolarCalculator(wing_area, wingspan, zero_lift_drag_coeff, oswald_effiency, required_lift_coef)
    k = drag_polar_calculator.calculate_induced_drag_factor()
    required_thrust = thrust_calculator.calculate_total_thrust_required(k)
    rate_of_climb_calculator = RateOfClimbCalculator(thrust_available, required_thrust, velocities, weight)
    excess_power = rate_of_climb_calculator.calc_excess_power()
    rate_of_climb = rate_of_climb_calculator.calc_rate_of_climb()
    rate_of_climb_calculator.print_results()
    x_axis = velocities
    plt.figure(1)
    plt.xlabel("Velocity (m/s)")
    plt.ylabel("Thrust Required (N)")
    plt.title("Thrust Required vs. Velocity")
    plt.plot(x_axis, required_thrust, marker ="o")
    plt.grid(True)
    plt.figure(2)
    plt.xlabel("Velocity (m/s)")
    plt.ylabel("Excess Power (W)")
    plt.title("Excess Power vs. Velocity")
    plt.plot(x_axis, excess_power, marker = "o")
    plt.grid(True)
    plt.figure(3)
    plt.xlabel("Velocity (m/s)")
    plt.ylabel("Rate of Climb (m/s)")
    plt.title("Rate of Climb vs. Velocity")
    plt.plot(x_axis, rate_of_climb, marker = "o")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()
