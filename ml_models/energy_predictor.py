from pymatgen.core import Composition
import random

class EnergyPredictor:

    def __init__(self):

        print("Energy proxy ready")

    def predict_energy(self,composition):

        formula = ""

        for el,amt in composition.items():

            formula += f"{el}{amt}"

        comp = Composition(formula)

        score = 0

        core = ["Fe","Co","Ni","Mn"]

        for el,amt in composition.items():

            if el in core:

                score -= amt*0.5

            else:

                score += amt*0.3

        score += random.uniform(-10,10)

        return score