class Vehicle:
    def __init__(self, brand, model):
        if not isinstance(brand, str) or not isinstance(model, str):
            raise TypeError("Brand dan model harus berupa string.")

        if brand.strip() == "" or model.strip() == "":
            raise ValueError("Brand dan model tidak boleh kosong.")

        self.brand = brand.strip().title()
        self.model = model.strip().title()

    def drive(self):
        print(f">>> {self.brand} {self.model} sedang beroperasi.")