class ExplainabilityEngine:


    def explain(self,candidate):

        explanation=[]

        hull=candidate.get("hull",0)

        mag=candidate.get("magnetic_score",0)


        if hull<5:

            explanation.append("Near thermodynamic stability")

        elif hull<20:

            explanation.append("Moderate stability")


        if mag>70:

            explanation.append("Strong magnetic response")

        elif mag>40:

            explanation.append("Good magnetic behavior")


        if candidate["penalties"]>0:

            explanation.append("Penalized for instability risk")


        return ", ".join(explanation)


    def generate_explanations(self,candidates):

        with open("explanations.txt","w") as f:

            for c in candidates[:20]:

                exp=self.explain(c)

                f.write(

                    str(c["composition"])
                    +" -> "
                    +exp+"\n"

                )