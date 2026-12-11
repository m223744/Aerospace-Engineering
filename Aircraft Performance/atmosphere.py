#!python3
import math

"""
Exponential Atmospheric Density Approximation
p(h) -- density at altitude 
p_0 -- density at sea level (1.225 kg/m3)
h = geometric altitude (m)
H = scale height (8500m)
e = euler's number

p(h) = p_0*e^(-h/H)

Based on a simplified version of the International Standard Atmosphere (ISA) equation.
"""


class AtmosphericDensityCalculator():
    def __init__(self, p_0: float, scale_height: float, altitudes: list):
        self.p_0 = p_0
        self.scale_height = scale_height
        self.altitudes = altitudes
        self.results = {
            "Altitudes": self.altitudes,
            "Density": []
        }

    def isa_atmospheric_density_approx_calc(self):
        self.results["Density"] = []
        for alt in self.altitudes:
            density = self.p_0 * (math.exp(-alt / self.scale_height ))
            self.results["Density"].append(density)
        return self.results["Density"]
    
    def printResults(self):
        print(f"{' '.join(str(key) for key in self.results.keys())}")
        for i in range(len(self.altitudes)):
            print(f"{self.results['Altitudes'][i]} {self.results['Density'][i]:.4f}")

def main():
    altitudes = [0, 1000, 3000, 5000, 8000, 10000]
    p_0 = 1.225
    scale_height = 8500
    densityCalc = AtmosphericDensityCalculator(p_0, scale_height, altitudes)
    densityCalc.isa_atmospheric_density_approx_calc()
    density_list = densityCalc.results["Density"]

    densityCalc.printResults()
    return


if __name__ == '__main__':
    main()