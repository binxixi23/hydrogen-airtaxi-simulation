# economic_model.py

class EconomicPricingModel:
    def __init__(self, distance_km=40.0):
        self.distance_km = distance_km
        # Các hằng số giá cước từ tài liệu hệ thống (USD/km)
        self.ROBOTAXI_EARLY_RATE = 0.70 
        self.EVTOL_EARLY_RATE = 2.20 
        
        self.ROBOTAXI_MASS_RATE = 0.35
        self.EVTOL_MASS_RATE = 0.95

    def calculate_trip_costs(self):
        """Tính toán chi phí cho hành trình cụ thể (ví dụ: Bellaire về Katy)"""
        early_stage_costs = {
            "Ground Robotaxi": self.distance_km * self.ROBOTAXI_EARLY_RATE, 
            "Hydrogen eVTOL": self.distance_km * self.EVTOL_EARLY_RATE 
        }
        
        mass_adoption_costs = {
            "Ground Robotaxi": self.distance_km * self.ROBOTAXI_MASS_RATE,
            "Hydrogen eVTOL": self.distance_km * self.EVTOL_MASS_RATE
        }
        
        return early_stage_costs, mass_adoption_costs

    def generate_report(self):
        early, mass = self.calculate_trip_costs()
        report = (
            f"=== ECONOMIC BREAKDOWN FOR {self.distance_km} KM ROUTE ===\n"
            f"[EARLY-STAGE] Robotaxi: ${early['Ground Robotaxi']:.2f} USD | eVTOL: ${early['Hydrogen eVTOL']:.2f} USD\n" 
            f"[MASS ADOPTION] Robotaxi: ${mass['Ground Robotaxi']:.2f} USD | eVTOL: ${mass['Hydrogen eVTOL']:.2f} USD\n"
            f"💡 Note: Mass adoption cuts eVTOL costs by {((early['Hydrogen eVTOL'] - mass['Hydrogen eVTOL'])/early['Hydrogen eVTOL'])*100:.1f}%\n" 
        )
        return report
