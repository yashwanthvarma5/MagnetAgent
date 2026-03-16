class ScoringAgent:

    def score(self,candidate):

        hull=candidate.get("hull_distance",50)

        mag=candidate.get("magnetic_score",0)

        uncertainty=candidate.get("uncertainty",0)


        # Stability score (lower hull better)
        stability_score=max(0,50-hull)


        # Magnetic contribution
        magnetic_score=mag*0.5


        base_score=stability_score+magnetic_score


        # Exploration bonus (V11 feature)
        exploration_bonus=uncertainty*10


        final_score=base_score+exploration_bonus


        candidate["stability_score"]=round(stability_score,2)

        candidate["magnetic_component"]=round(magnetic_score,2)

        candidate["exploration_bonus"]=round(exploration_bonus,2)

        candidate["final_score"]=round(final_score,2)


        return candidate