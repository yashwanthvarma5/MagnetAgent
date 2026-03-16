import random


class FastFilterAgent:

    def __init__(self):

        self.structures=[

            "BCC","FCC","HCP",

            "L10","B2","DO22",

            "1:5","2:14:1",

            "Boride","Carbide"

        ]


    def evaluate(self,candidate):

        # ensure fields exist
        if "penalties" not in candidate:

            candidate["penalties"]=0


        if "magnetic_score" not in candidate:

            candidate["magnetic_score"]=0


        structure=random.choice(

            self.structures

        )


        hull=random.uniform(0,60)


        candidate["structure"]=structure

        candidate["hull_distance"]=round(hull,2)


        # stability labels
        if hull<5:

            label="Highly Stable"

        elif hull<15:

            label="Stable"

        elif hull<30:

            label="MetaStable"

        else:

            label="Unstable"

            candidate["penalties"]+=1


        candidate["stability_label"]=label


        return candidate