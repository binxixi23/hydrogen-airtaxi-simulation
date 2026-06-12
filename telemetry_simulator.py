# telemetry_simulator.py
import random

class SafetyTelemetrySimulator:
    def __init__(self):
        # Ngưỡng an toàn quốc tế cho hệ thống Hydro 700-Bar
        self.CRITICAL_TEMP_C = 110.0
        self.MAX_LEAK_PPM = 10000  # Ngưỡng rò rỉ 1% (10,000 PPM)

    def generate_live_sensors(self, scenario="normal"):
        """Giả lập dữ liệu thời gian thực từ phần cứng máy bay"""
        if scenario == "normal":
            temp = random.uniform(25.0, 55.0)
            leak = random.randint(50, 400)
        elif scenario == "leakage":
            temp = random.uniform(40.0, 65.0)
            leak = random.randint(11000, 15000) # Vượt mức 10k ppm
        elif scenario == "fire":
            temp = random.uniform(112.0, 130.0) # Vượt mức 110 độ C
            leak = random.randint(1000, 5000)
        return temp, leak

    def process_ai_safety_logic(self, temp, leak):
        """Thuật toán mạng thần kinh biên đưa ra quyết định xử lý rủi ro"""
        status = "OPERATIONAL"
        action = "None - Systems holding nominal metrics."
        
        if temp >= self.CRITICAL_TEMP_C:
            status = "CRITICAL EMERGENCY (FIRE)"
            action = "🚨 ACTUATING TPRD VALVE: Venting compressed H2 vertically. Gas dissipating safely."
        elif leak >= self.MAX_LEAK_PPM:
            status = "SYSTEM HAZARD (LEAK)"
            action = "⚠️ SOLENOID LOCKDOWN: Microscopic leak >1% detected. Isolating primary 700-Bar tanks."
            
        return {"status": status, "action": action}
