# main.py
import time
from economic_model import EconomicPricingModel
from telemetry_simulator import SafetyTelemetrySimulator
from flight_physics import FlightPhysicsCalculator

def run_ecosystem_simulation():
    print("🚀 INITIALIZING GREEN HYDROGEN EVTOL SIMULATION ECOSYSTEM\n")
    time.sleep(1)
    
    # 1. Chạy Module Kinh Tế (Tuyến đường Bellaire - Katy: 40km)
    eco = EconomicPricingModel(distance_km=40.0)
    print(eco.generate_report())
    
    # 2. Chạy Module Vật Lý Bay (Mang theo 400kg nhiên liệu)
    physics = FlightPhysicsCalculator()
    results = physics.calculate_range(source_weight_kg=400.0)
    print("=== PROPULSION PHYSICS ANALYSIS ===")
    print(f"🔋 Battery-Powered: Range = {results['Battery']['range_km']:.1f} km | Endurance = {results['Battery']['time_mins']:.1f} mins")
    print(f"💧 Hydrogen-Powered: Range = {results['Hydrogen']['range_km']:.1f} km | Endurance = {results['Hydrogen']['time_mins']:.1f} mins ({results['Hydrogen']['time_mins']/60:.1f} hours)")
    print(f"📈 Hydro Advantage: {results['Hydrogen']['range_km'] / results['Battery']['range_km']:.1f}x longer operating radius.\n")
    
    # 3. Chạy Module Giả Lập Cảm Biến AI An Toàn
    simulator = SafetyTelemetrySimulator()
    scenarios = ["normal", "leakage", "fire"]
    
    print("=== LIVE AI TELEMETRY SAFETY SIMULATION ===")
    for scene in scenarios:
        temp, leak = simulator.generate_live_sensors(scenario=scene)
        decision = simulator.process_ai_safety_logic(temp, leak)
        print(f"[{scene.upper()} SCENARIO]")
        print(f" -> Sensors: Temp = {temp:.1f}°C | Leak = {leak} PPM")
        print(f" -> AI Brain State: {decision['status']}")
        print(f" -> Action Executed: {decision['action']}\n")
        time.sleep(0.5)

if __name__ == "__main__":
    run_ecosystem_simulation()
