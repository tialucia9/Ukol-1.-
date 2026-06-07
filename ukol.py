class Locality:
    def __init__(self, name, locality_coeficient):
        self.name = name
        self.locality_coefficient = locality_coeficient
        
class Property:
    def __init__(self, locality):
        self.locality = locality

from math import ceil

class Estate(Property):
    coefficients = {
        "land": 0.85,
        "building site": 9,
        "forrest": 0.35,
        "garden": 2
    }

    def __init__(self, locality, estate_type, area):
        super(). __init__(locality)
        self.estate_type = estate_type
        self.area = area

    def calculate_tax(self):
        tax = (
            self.area
           * Estate.coefficients[self.estate_type]
           * self.locality.locality_coefficient
        )
        return ceil(tax)
    
class Residence(Property):
    def __init__(self, locality, area, commercial):
        super().__init__(locality)
        self.area = area
        self.comercial = commercial

    def calculate_tax(self):
        tax = self.area * self.locality.locality_coefficient * 15
        
        if self.comercial:
          tax *= 2

        return tax
    
manetin = Locality("Maětín", 0.8)
brno = Locality("Brno", 3)

pozemek = Estate(manetin, "land", 900)
dum = Residence(manetin, 120, False)
kancelar = Residence(brno, 90, True)

print(pozemek.calculate_tax())
print(dum.calculate_tax())
print(kancelar.calculate_tax())