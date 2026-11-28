from abc import ABC, abstractmethod


class EnergyUnit(ABC):
    def __init__(self, unit_id: str, nominal_power_kw: float, efficiency: float):
        self.unit_id = unit_id
        self._nominal_power_kw = float(nominal_power_kw)
        self.__efficiency = 0.0
        self.efficiency = efficiency

    @property
    def efficiency(self) -> float:
        return self.__efficiency

    @efficiency.setter
    def efficiency(self, value: float):
        if not (0.0 < value <= 1.0):
            raise ValueError(f"Invalid efficiency {value}: must be in (0,1].")
        self.__efficiency = float(value)

    @abstractmethod
    def compute_output_kw(self, input_resource: float) -> float:
        pass

    def __str__(self) -> str:
        return (f"[{self.unit_id}], Nominal: {self._nominal_power_kw:.1f} kW "
                f"| Eta: {self.efficiency * 100:.1f}%")

    def __repr__(self) -> str:
        return (f"{self.__class__.__name__}('{self.unit_id}', "
                f"{self._nominal_power_kw}, {self.efficiency})")


class GasTurbine(EnergyUnit):
    def __init__(self, unit_id: str, nominal_power_kw: float,
                 efficiency: float, inlet_temp_k: float):
        super().__init__(unit_id, nominal_power_kw, efficiency)
        self.inlet_temp_k = float(inlet_temp_k)

    def compute_output_kw(self, fuel_thermal_kw: float) -> float:
        net_power = fuel_thermal_kw * self.efficiency
        return min(net_power, self._nominal_power_kw)


class SolarThermalCollector(EnergyUnit):
    def __init__(self, unit_id: str, nominal_power_kw: float,
                 efficiency: float, area_m2: float):
        super().__init__(unit_id, nominal_power_kw, efficiency)
        self.area_m2 = float(area_m2)

    def compute_output_kw(self, irradiance_w_m2: float) -> float:
        incident_kw = irradiance_w_m2 * self.area_m2 / 1000.0
        return min(incident_kw * self.efficiency, self._nominal_power_kw)


class HybridPowerPlant:
    def __init__(self, plant_name: str):
        self.plant_name = plant_name
        self._units: list[EnergyUnit] = []

    def add_unit(self, unit: EnergyUnit):
        if not isinstance(unit, EnergyUnit):
            raise TypeError("Only EnergyUnit subclasses can be added.")
        self._units.append(unit)

    def __len__(self) -> int:
        return len(self._units)

    def __str__(self) -> str:
        header = f"=== Power Plant: {self.plant_name} ({len(self)} units) ==="
        details = "\n".join(f"  - {u}" for u in self._units)
        return f"{header}\n{details}"

    def total_production_kw(self, operating_inputs: dict[str, float]) -> float:
        total = 0.0
        for unit in self._units:
            inp = operating_inputs.get(unit.unit_id, 0.0)
            total += unit.compute_output_kw(inp)
        return total


if __name__ == "__main__":
    plant = HybridPowerPlant("Plant A")
    plant.add_unit(GasTurbine("GT1", 5000, 0.35, 1400))
    plant.add_unit(SolarThermalCollector("ST1", 800, 0.60, 1500))

    print(plant)
    print(plant.total_production_kw({"GT1": 12000, "ST1": 900}))
