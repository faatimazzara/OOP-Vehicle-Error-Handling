from vehicle import Vehicle


class Truck(Vehicle):
    def __init__(self, brand, model, load_capacity):
        super().__init__(brand, model)

        if not isinstance(load_capacity, (int, float)):
            raise TypeError("Kapasitas harus berupa angka.")

        if load_capacity <= 0:
            raise ValueError("Kapasitas harus lebih dari 0.")

        self.load_capacity = float(load_capacity)
        self.current_load = 0

    def load(self, weight):
        if not isinstance(weight, (int, float)):
            raise TypeError("Berat muatan harus berupa angka.")

        if weight <= 0:
            raise ValueError("Berat muatan harus lebih dari 0.")

        if self.current_load + weight > self.load_capacity:
            raise OverflowError(
                f"Total muatan melebihi kapasitas maksimum ({self.load_capacity} kg)."
            )

        self.current_load += weight
        print(f">>> Muatan {weight} kg berhasil ditambahkan.")
        print(f">>> Total muatan saat ini: {self.current_load} kg.")