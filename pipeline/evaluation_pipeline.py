from utils.uncertainty import UncertaintyEstimator
from utils.diversity import DiversityFilter


class EvaluationPipeline:

    def __init__(

        self,
        fast_filter,
        magnetic_agent,
        scoring_agent

    ):

        self.fast_filter=fast_filter

        self.magnetic_agent=magnetic_agent

        self.scoring_agent=scoring_agent


        # V11 systems
        self.uncertainty=UncertaintyEstimator()

        self.diversity=DiversityFilter()



    def evaluate(self,candidate):

        candidate=self.fast_filter.evaluate(candidate)


        candidate=self.magnetic_agent.evaluate(candidate)


        # ensure magnetic exists
        if "magnetic_score" not in candidate:

            candidate["magnetic_score"]=0


        # uncertainty estimation
        candidate["uncertainty"]=self.uncertainty.estimate(candidate)


        # scoring
        candidate=self.scoring_agent.score(candidate)


        # diversity penalty
        if not self.diversity.is_diverse(candidate):

            candidate["final_score"]=round(

                candidate.get("final_score",0)*0.7,

                2

            )


        return candidate