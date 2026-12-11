#!python3
import math 



"""
Build a class named DragPolarCalculator that accepts the aircraft parameters and calculates:
1. Wing aspect ratio.
2. Induced drag factor (k).
3. Parasite drag coefficient.
4. Induced drag coefficient.
5. Total drag coefficient.
"""

class DragPolarCalculator():
    def __init__(self, wing_area, wingspan, zero_lift_drag_coef, oswald_eff, lift_coefficients):
        self.wing_area = wing_area #S
        self.wingspan = wingspan #b
        self.zero_lift_drag_coef = zero_lift_drag_coef #CD0
        self.oswald_eff = oswald_eff #e 
        self.lift_coeff = lift_coefficients #CL 
        self.results = {
            "Aspect Ratio": {
                "value": [],
                "units": ""
            },
            "Induced Drag Factor": {
                "value": [],
                "units": ""
            },
            "Parasitic Drag Coefficient": {
                "value": self.zero_lift_drag_coef,
                "units": ""
            },
            "Induced Drag Coefficient": {
                "value": [],
                "units": ""
            },
            "Total Drag Coefficient": {
                "value": [],
                "units": ""
            }
        }

    def calculate_wing_aspect_ratio(self) -> float:
        """AR = b**2/S"""
        AR = self.wingspan ** 2 / self.wing_area
        self.results["Aspect Ratio"]["value"] = AR
        self.aspect_ratio = AR 
        return self.aspect_ratio
    
    def calculate_induced_drag_factor(self):
        """k = 1 / (pi*e*AR) """
        induced_drag_factor = 1 / (math.pi*self.oswald_eff*self.calculate_wing_aspect_ratio())
        self.results["Induced Drag Factor"]["value"] = induced_drag_factor
        return induced_drag_factor
    
    def calculate_induced_drag(self):
        """CDinduced = k*Cl**2"""
        k = self.calculate_induced_drag_factor()
        self.results["Induced Drag Coefficient"]["value"] = []
        induced_drag = [k * lift_coef ** 2 for lift_coef in self.lift_coeff]
        self.results["Induced Drag Coefficient"]["value"].extend(induced_drag)
        return induced_drag
    
    def calculate_total_drag(self):
        total_drag = [] 
        induced = self.calculate_induced_drag()
        self.results["Total Drag Coefficient"]["value"] = []
        for i in range(len(induced)):
            total_drag.append(induced[i] + self.zero_lift_drag_coef)
            self.results["Total Drag Coefficient"]["value"].append(induced[i] + self.zero_lift_drag_coef)
        return total_drag
    
    def calculate_max_efficiency_lift_coefficient(self):
        """cL_max = sqrt((CD0/k))"""
        k = self.calculate_induced_drag_factor()
        cL_max_efficiency = math.sqrt((self.zero_lift_drag_coef / k))
        self.cL_max_efficiency = cL_max_efficiency
        self.results["CL Max"] = {
            "value": self.cL_max_efficiency,
            "units": ""
        }
        return cL_max_efficiency

    def calculate_max_lift_to_drag_ratio(self):
        k = self.calculate_induced_drag_factor()
        cL_max = self.calculate_max_efficiency_lift_coefficient()
        self.max_total_drag = self.zero_lift_drag_coef + (k * cL_max**2)
        self.results["Max Total Drag"] = {
            "value": self.max_total_drag,
            "units": ""
        }
        self.LD_max = self.cL_max_efficiency / self.max_total_drag
        self.results["LD Max"] = {
            "value": self.LD_max,
            "units": ""
        }
        return self.LD_max

    
    def print_results(self):
        keys = " ".join(str(key) + ' ' + str(value['units']) for key, value in self.results.items())
        print(f"{'Lift Coefficient':<15} {keys:<15}")
        for i in range(len(self.results["Total Drag Coefficient"]["value"])):
            print(f"{self.lift_coeff[i]:<20} {self.results['Aspect Ratio']['value']:<20.5f} {self.results['Induced Drag Factor']['value']:<20.5f} {self.results['Parasitic Drag Coefficient']['value']:<20.5f} {self.results['Induced Drag Coefficient']['value'][i]:<20.5f} {self.results['Total Drag Coefficient']['value'][i]:<20.5f}")

    def print_max_results(self):
        print(f"{'Maximum Lift Coefficient':<15} {'Maximum Total Drag Coefficient':<15} {'LD Max':<15}")
        print(f"{self.cL_max_efficiency:<15.3f} {self.max_total_drag:<15.3f} {self.LD_max:<15.3f}")
                       

        

def main():
    wing_area = 16.5 #m2
    wingspan = 10.9 #m
    zero_lift_drag_coef = 0.025
    oswald_eff = 0.80
    lift_coefficients = [0.2, 0.4, 0.6, 0.8, 1.0, 1.2]
    drag_calculator = DragPolarCalculator(wing_area, wingspan, zero_lift_drag_coef, oswald_eff, lift_coefficients)
    drag_calculator.calculate_total_drag()
    drag_calculator.print_results()
    drag_calculator.calculate_max_lift_to_drag_ratio()
    drag_calculator.print_max_results()
    return

if __name__ == "__main__":
    main()
