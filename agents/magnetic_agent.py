class MagneticAgent:

    def evaluate(self,candidate):

        comp=candidate["composition"]

        score=0


        if "Fe" in comp:
            score+=comp["Fe"]*0.8

        if "Co" in comp:
            score+=comp["Co"]*1.0

        if "Ni" in comp:
            score+=comp["Ni"]*0.6

        if "Mn" in comp:
            score+=comp["Mn"]*0.4


        prototype=candidate.get("prototype","")


        # structure bonuses
        if prototype=="L10":
            score+=15

        if prototype=="B2":
            score+=10

        if prototype=="DO22":
            score+=18

        if prototype=="1:5":
            score+=25

        if prototype=="2:14:1":
            score+=35

        if prototype=="BCC":
            score+=5

        if prototype=="FCC":
            score+=5


        candidate["magnetic_score"]=score


        if score<15:

            candidate["penalties"]+=1


        return candidate