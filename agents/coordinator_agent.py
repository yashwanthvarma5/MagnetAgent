class CoordinatorAgent:

    def __init__(self):

        self.element_scores={}

        self.best=[]


    def learn(self,candidates):

        for c in candidates:

            score=c.get("final_score",0)

            composition=c.get("composition",{})


            if score>45:

                for el in composition:

                    if el not in self.element_scores:

                        self.element_scores[el]=0


                    self.element_scores[el]+=1


            if score>50:

                self.best.append(c)


        # keep best limited
        self.best=sorted(

            self.best,

            key=lambda x:x.get("final_score",0),

            reverse=True

        )[:20]


        self.print_learning()



    def print_learning(self):

        ranked=sorted(

            self.element_scores.items(),

            key=lambda x:x[1],

            reverse=True

        )


        print("Top elements:")


        for el,count in ranked[:5]:

            print(el,count)



    def top_candidates(self):

        return self.best[:5]