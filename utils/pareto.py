class ParetoSelector:

    def dominates(self,a,b):

        a_score=a.get("final_score",0)
        b_score=b.get("final_score",0)

        a_mag=a.get("magnetic_score",0)
        b_mag=b.get("magnetic_score",0)


        better_or_equal=(
            a_score>=b_score
            and a_mag>=b_mag
        )

        strictly_better=(
            a_score>b_score
            or a_mag>b_mag
        )

        return better_or_equal and strictly_better


    def get_frontier(self,candidates):

        frontier=[]

        for c in candidates:

            dominated=False

            for other in candidates:

                if other==c:
                    continue

                if self.dominates(other,c):

                    dominated=True
                    break


            if not dominated:

                frontier.append(c)


        frontier=sorted(

            frontier,

            key=lambda x:x.get("final_score",0),

            reverse=True

        )

        return frontier