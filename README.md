# Hybrid Power Plant Model

An object-oriented Python model of a hybrid power plant that combines
different energy conversion units (gas turbines and solar thermal
collectors) and calculates the plant's total power output.

## Features
- **EnergyUnit** (abstract base class): defines the common interface for
  all units (ID, nominal power, efficiency) and validates that efficiency
  is in the range (0, 1].
- **GasTurbine**: computes net power from the fuel thermal input,
  limited by the nominal power.
- **SolarThermalCollector**: computes output power from solar irradiance
  and collector area, limited by the nominal power.
- **HybridPowerPlant**: manages a collection of units and computes the
  total production for a given set of operating inputs.

## Physical Model
**Gas turbine:**

$$P_{GT} = \min(Q_{fuel} \times \eta,\ P_{nominal})$$

**Solar thermal collector:**

$$P_{ST} = \min\left(\frac{G \times A}{1000} \times \eta,\ P_{nominal}\right)$$

| Symbol | Meaning | Unit |
|---|---|---|
| Q_fuel | Fuel thermal input | kW |
| G | Solar irradiance | W/m² |
| A | Collector area | m² |
| η | Efficiency | - |
| P_nominal | Nominal power | kW |

## Concepts Used
Abstraction (ABC), inheritance, polymorphism, encapsulation
(properties and setters), and type hints.

## Usage
```python
from hybrid_power_plant import HybridPowerPlant, GasTurbine, SolarThermalCollector

plant = HybridPowerPlant("Plant A")
plant.add_unit(GasTurbine("GT1", 5000, 0.35, 1400))
plant.add_unit(SolarThermalCollector("ST1", 800, 0.60, 1500))

print(plant)
print(plant.total_production_kw({"GT1": 12000, "ST1": 900}))  # 5000.0
```

## Requirements
Python 3.9+ (no external libraries required)
