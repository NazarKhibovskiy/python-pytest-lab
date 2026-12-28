class TankLevelManager:
    LITERS_TO_GALLONS = 0.264172

    def __init__(self, capacity, current_level=0):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self.current_level = current_level

    def add_fluid(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Amount must be a number")
        if amount < 0:
            raise ValueError("Amount cannot be negative")
        if self.current_level + amount > self.capacity:
            raise OverflowError("Tank overflow")
        self.current_level += amount

    def liters_to_gallons(self, liters):
        return round(liters * self.LITERS_TO_GALLONS, 2)

    def get_pump_status(self):
        fill_ratio = self.current_level / self.capacity
        if self.current_level <= 0:
            return "DRY_RUN_ALARM"
        if fill_ratio >= 0.90:
            return "HIGH_LEVEL_ALARM"
        return "NORMAL"