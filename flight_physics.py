# flight_physics.py

class FlightPhysicsCalculator:
    def __init__(self, aircraft_mass_kg=2000.0, required_power_kw=180.0):
        self.aircraft_mass = aircraft_mass_kg
        self.required_power = required_power_kw
        self.cruise_speed_kmh = 250.0  # Tốc độ bay ~155 mph
        
        # Mật độ năng lượng (Wh/kg)
        self.H2_ENERGY_DENSITY = 33000.0
        self.BATTERY_ENERGY_DENSITY = 250.0
        self.FUEL_CELL_EFFICIENCY = 0.50 # Hiệu suất chuyển đổi 50%

    def calculate_range(self, source_weight_kg=400.0):
        """Tính toán thời gian bay và tầm xa dựa trên khối lượng hệ thống năng lượng"""
        # 1. Đối với hệ thống Pin Lithium
        battery_energy_kwh = (source_weight_kg * self.BATTERY_ENERGY_DENSITY) / 1000.0
        battery_flight_time_hours = battery_energy_kwh / self.required_power
        battery_range_km = battery_flight_time_hours * self.cruise_speed_kmh
        
        # 2. Đối với hệ thống Tế bào nhiên liệu Hydro lỏng
        h2_energy_kwh = (source_weight_kg * self.H2_ENERGY_DENSITY * self.FUEL_CELL_EFFICIENCY) / 1000.0
        h2_flight_time_hours = h2_energy_kwh / self.required_power
        h2_range_km = h2_flight_time_hours * self.cruise_speed_kmh
        
        return {
            "Battery": {"time_mins": battery_flight_time_hours * 60, "range_km": battery_range_km},
            "Hydrogen": {"time_mins": h2_flight_time_hours * 60, "range_km": h2_range_km}
        }
