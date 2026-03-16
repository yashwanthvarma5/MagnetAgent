import random


class ProposalAgent:

    def __init__(self):

        self.elements=[

            "Fe","Co","Ni","Mn",

            "Cr","V","Ti",

            "Zr","Hf",

            "Mo","W",

            "B","C","N",

            "Al","Si","P"

        ]


    def propose(self):

        num_elements=random.randint(2,5)

        chosen=random.sample(

            self.elements,

            num_elements

        )


        values=[

            random.randint(10,80)

            for _ in range(num_elements)

        ]


        total=sum(values)


        composition={}

        for i,el in enumerate(chosen):

            composition[el]=int(

                (values[i]/total)*100

            )


        return composition