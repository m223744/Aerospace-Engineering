#!python
# import numpy as np
# import pandas as pd

# L = .5*ro*(velocity=**2)*S*cL
# ro = density (kg/m3)
# velocity= = velocity=elocity (m/s)
# S = Wing ref area (m2)
# cL = coefficient of lift (dimensionless)

# D = .5*ro*(velocity=**2)*S*cD
# cD = coefficient of drag (dimensionless)

class BasicAeroVariables():
    def __init__(self, air_density, velocity, wing_area: float, coef_lift: float, coef_drag: float):
        self.air_density = air_density
        self.velocity = velocity
        self.wing_area = wing_area
        self.coef_lift = coef_lift
        self.coef_drag = coef_drag
        self.results = {
            "Altitudes": {
                "value": [],
                "units": "m"
            },
            "Air Density": {
                "value": [],
                "units": "kg/m3"
            },
            "Velocity": {
                "value": self.velocity,
                "units": "m/s"
            },
            "Dynamic Pressure" : {
                "value" : [],
                "units" : "Pa"
            },
            "Lift": {
                "value" : [],
                "units": "N"
            },
            "Drag": {
                "value": [],
                "units": "N"
            },
            "LD": {
                "value": [],
                "units": ""
            }
        }
    def calculate_performance(self):
        if isinstance(self.velocity, list):
            for vel in self.velocity:
                self.results["Dynamic Pressure"]["value"].append(self.calc_dynPressure(vel))
                self.results["Lift"]["value"].append(self.calc_lift())
                self.results["Drag"]["value"].append(self.calc_drag())
                self.results["LD"]["value"].append(self.calc_lift_over_drag())
        else:
            self.results["Dynamic Pressure"]["value"].extend(self.calc_dynPressure(self.velocity))
            self.results["Lift"]["value"].extend(self.calc_lift())
            self.results["Drag"]["value"].extend(self.calc_drag())
            self.results["LD"]["value"].extend(self.calc_lift_over_drag())

    def calc_dynPressure(self, velocity):
        if isinstance(self.air_density, (float, int)):
            dpx= .5*self.air_density*(velocity**2)
            self.dynPx = dpx
            return self.dynPx
        else: 
            self.dynPx = []
            for i in range(len(self.air_density)):
                dpx = .5*self.air_density[i]*(velocity**2)
                self.dynPx.append(dpx)
            return self.dynPx
    
    def calc_lift(self):
        if isinstance(self.dynPx, (int, float)):
            lift = self.dynPx*self.wing_area*self.coef_lift
            self.lift = lift
            return lift
        else:
            self.lift = []
            for i in range(len(self.dynPx)):
                lift = self.dynPx[i]*self.wing_area*self.coef_lift
                self.lift.append(lift)
            return self.lift
        
    
    def calc_drag(self):
        if isinstance(self.dynPx, (int, float)):
            drag = self.dynPx*self.wing_area*self.coef_drag
            self.drag = drag
            return drag
        else:
            self.drag = []
            for i in range(len(self.dynPx)):
                drag = self.dynPx[i]*self.wing_area*self.coef_drag
                self.drag.append(drag)
            return self.drag

    def calc_lift_over_drag(self):
        if isinstance(self.lift, (float, int)) and isinstance(self.drag, (float,int)):
            ld = self.lift/self.drag
            self.ld = ld
            return ld
        elif isinstance(self.lift, list) and isinstance(self.drag, list):
            self.ld = []
            if len(self.lift) == len(self.drag):
                for i in range(len(self.lift)):
                    ld = self.lift[i] / self.drag[i]
                    self.ld.append(ld)
                return self.ld


    def print_results(self):
        keys = " ".join(str(key) + ' ' + str(value['units']) for key, value in self.results.items())
        print(f"{keys:<15}")
        if isinstance(self.velocity, list):
            for i in range(len(self.velocity)):
                if "Altitudes" in self.results and (len(self.results["Altitudes"]['value']) != 0):
                    print(f"{self.results['Altitudes']['value'][i]:<15.2f} {self.results['Velocity']['value'][i]:<15.2f} {self.results['Dynamic Pressure']['value'][i]:<15.2f} {self.results['Lift']['value'][i]:<15.2f} {self.results['Drag']['value'][i]:<15.2f} {self.results['LD']['value'][i]:<15.2f}")
                else:
                    print(f"{self.results['Velocity']['value'][i]:<15.2f} {self.results['Dynamic Pressure']['value'][i]:<15.2f} {self.results['Lift']['value'][i]:<15.2f} {self.results['Drag']['value'][i]:<15.2f} {self.results['LD']['value'][i]:<15.2f}")
        else:
            for i in range(len(self.results["Air Density"]["value"])):
                print(f"{self.results['Altitudes']['value'][i]:<15.2f} {self.results['Air Density']['value'][i]:<15.2f} {self.velocity:<15.2f} {self.results['Dynamic Pressure']['value'][i]:<15.2f} {self.results['Lift']['value'][i]:<15.2f} {self.results['Drag']['value'][i]:<15.2f} {self.results['LD']['value'][i]:<15.2f}")

def main() -> None:
    air_density = 1.225 
    velocity=[100, 150, 200] 
    wing_area = 16.5 
    coef_lift = 0.5
    coef_drag = 0.035
    aeroEquations = BasicAeroVariables(air_density, velocity, wing_area, coef_lift, coef_drag)
    aeroEquations.calculate_performance()
    # aeroEquations.calc_dynPressure(velocity)
    # aeroEquations.calc_lift()
    # aeroEquations.calc_drag()
    # aeroEquations.calc_lift_over_drag()
    # aeroEquations.generate_results()
    aeroEquations.print_results()
    return

if __name__ == '__main__':
    main()

