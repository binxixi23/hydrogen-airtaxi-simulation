# 🛸 Green Hydrogen Urban Air Mobility System (eVTOL Simulator)

This open-source modeling project provides a comprehensive framework for physics calculations, data safety controls, and economic forecasts for self-driving flying taxis powered by **Green Hydrogen Fuel Cell** technology. The core objective is to free major metropolises from petroleum dependence and Lithium battery mining limitations.

---

## 📊 1. Post-Petroleum Economic Forecasts (40km / 25 miles route)

The source code mathematical model simulates a realistic urban congestion relief route (e.g., I-10 Houston, Bellaire to Katy):
* **Early-Stage:** The eVTOL flight cumber is higher at **$88.00 USD ($2.20/km)** due to initial infrastructure and vertiport construction costs.
* **Mass Adoption:** Costs are heavily optimized down to **$38.00 USD ($0.95/km)** thanks to a stable localized hydrogen supply chain.

### Market Pricing & Ride Fare Matrix
Here is the core simulation projection layout comparing ground and air tiers across different infrastructure eras:

![Market Pricing Matrix](market_pricing_matrix.png)

*Note: The calculated economic shift is automatically visualized and saved to `assets/hydrogen_price_trend.png` upon running the simulation script.*

---

## 🕊 2. Geopolitical Energy Independence

Unlike gasoline vehicles subject to global oil market price manipulation, the Green Hydrogen system provides absolute peace of mind for users:
1. **On-Site Production:** Hydrogen is generated through solar and wind water electrolysis directly within domestic boundaries.
2. **Fixed Fare Rates:** Citizens are guaranteed a flat energy price, never spiking due to international wars or global supply chain disruptions.

### Multi-Modal Transit Flow Topology
The infographic below illustrates our automated landscape powered entirely by a renewable chemical energy backbone:

![Air Mobility System](Air%20Mobility%20System.png)

---

## 🛡 3. Active 700-Bar Explosion-Proof Safety Architecture

The code model includes three layers of physical protection combined with the vehicle's artificial neural network:
* **Type IV Carbon Fiber Enclosure:** Withstands high-velocity mechanical impacts.
* **Electrochemical Sensors (Sniffer Arrays):** Detect minute Hydrogen molecules. If concentration exceeds 1% (10,000 ppm), AI automatically locks the entire fuel supply system.
* **Automatic Thermal Pressure Relief Device (TPRD):** When tank shell temperature hits $110^\circ\text{C}$ due to fire, a special alloy melts, activating full vertical gas discharge into the atmosphere. Because Hydrogen is 14 times lighter than air, the gas immediately dissipates upwards without igniting in the passenger cabin.

---

## ⚙️ 4. Core Mathematical Formula

The maximum flight time ($T_{max}$) required to maintain horizontal cruise speed is calculated dynamically via:

$$T_{max} = \frac{M_{source} \times D_{energy} \times \eta_{sys}}{P_{required}}$$

Where:
* $M_{source}$: Mass of the power source (kg)
* $D_{energy}$: Raw chemical energy density ($Wh/kg$)
* $\eta_{sys}$: System conversion efficiency (Battery = 1.0, Hydrogen Fuel Cell = 0.50)
* $P_{required}$: System electric power required for stable aerodynamic lift ($kW$)
