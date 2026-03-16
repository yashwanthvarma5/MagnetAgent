import csv


class Analytics:


    def run(self,candidates):

        sorted_candidates=sorted(

            candidates,

            key=lambda x:x.get("final_score",0),

            reverse=True

        )


        with open("top_candidates.csv","w",newline="") as f:

            writer=csv.writer(f)

            writer.writerow([

                "composition",
                "hull",
                "magnetic",
                "score"

            ])


            for c in sorted_candidates[:20]:

                writer.writerow([

                    c.get("composition"),
                    c.get("hull_distance"),
                    c.get("magnetic_score"),
                    c.get("final_score")

                ])



    def discovery_report(self,candidates):

        best=sorted(

            candidates,

            key=lambda x:x.get("final_score",0),

            reverse=True

        )[:10]


        with open("discovery_report.txt","w") as f:

            f.write("TOP DISCOVERIES\n\n")


            for c in best:

                f.write(

                    str(c.get("composition"))+

                    " Score:"+str(c.get("final_score"))+

                    " Hull:"+str(round(c.get("hull_distance",0),2))

                    +"\n"

                )



    def pareto_report(self,frontier):

        with open("pareto_frontier.txt","w") as f:

            f.write("PARETO FRONTIER\n\n")


            for c in frontier:

                f.write(

                    str(c.get("composition"))+

                    " Score:"+str(c.get("final_score"))

                    +"\n"

                )



    def explain(self,candidates):

        with open("explanations.txt","w") as f:

            for c in candidates[:30]:

                f.write(

                    "Candidate: "+str(c.get("composition"))+"\n"

                )


                f.write(

                    "Hull:"+str(c.get("hull_distance"))

                    +" Magnetic:"+str(c.get("magnetic_score"))

                    +" Score:"+str(c.get("final_score"))

                    +"\n\n"

                )