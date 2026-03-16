import random

class ActiveLearningAgent:

    def __init__(self):

        self.good_elements={}


    def learn(self,candidates):

        for c in candidates:

            score=c.get("final_score",0)

            if score<50:
                continue

            for el in c["composition"]:

                if el not in self.good_elements:

                    self.good_elements[el]=0

                self.good_elements[el]+=1


    def propose_elements(self):

        if not self.good_elements:

            return None


        ranked=sorted(

            self.good_elements.items(),

            key=lambda x:x[1],

            reverse=True

        )


        top=[x[0] for x in ranked[:6]]

        return top


    def bias_composition(self,composition):

        good=self.propose_elements()

        if not good:
            return composition


        for el in composition:

            if el in good:

                composition[el]+=random.randint(5,15)


        total=sum(composition.values())

        for el in composition:

            composition[el]=int(

                (composition[el]/total)*100

            )

        return composition