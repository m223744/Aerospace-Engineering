#!python3 
import atmosphere
import aircraftperformance

"""
Calculates atmospheric density at each altitude.
Calculates dynamic pressure at each altitude.
Calculates lift and drag at each altitude.
Calculates L/D.
Stores all results in a structured dictionary.
Prints the results.

"""

# def pretty_print_calculations(altitude_list, density_list, velocity, dynamic_pressure_list, lift_list, drag_list, ld_list):
#     print(f"{'Altitude':<15} {'Density':<15} {'Velocity':<15} {'Dynamic Pressure':<15} {'Lift':<15} {'Drag':<15} {'L/D':<15}")
#     for i in range(len(density_list)):
#         print(f"{altitude_list[i]:<15.3f} {density_list[i]:<15.3f} {velocity:<15} {dynamic_pressure_list[i]:<15.3f} {lift_list[i]:<15.3f} {drag_list[i]:<15.3f} {ld_list[i]:<15.3f}")

def main():
    velocity = 100 #m/s 
    wing_area = 16.5 #m2
    coef_lift = 0.50
    coef_drag = 0.035
    altitudes = [0, 2000, 4000, 6000, 8000, 10000]
    p_0 = 1.225
    scale_height = 8500
    AirDensityCalculator = atmosphere.AtmosphericDensityCalculator(p_0, scale_height, altitudes)
    stored_densities = AirDensityCalculator.isa_atmospheric_density_approx_calc()
    AircraftPerformanceCalculator = aircraftperformance.BasicAeroVariables(stored_densities, velocity, wing_area, coef_lift, coef_drag)
    AircraftPerformanceCalculator.results["Air Density"] = {"value": stored_densities, "units" : 'kg/m3'}
    AircraftPerformanceCalculator.results["Altitudes"] = {"value" : altitudes, "units" : "m"}
    AircraftPerformanceCalculator.calculate_performance()
    AircraftPerformanceCalculator.print_results()
    return 

if __name__ == "__main__":
    main()

    