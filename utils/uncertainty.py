import random

class UncertaintyEstimator:

    def estimate(self,candidate):

        hull=candidate.get("hull_distance",50)
        mag=candidate.get("magnetic_score",0)

        hull_uncertainty=min(hull/50,1)

        mag_uncertainty=1-(mag/100)

        noise=random.uniform(0,0.1)

        uncertainty=(hull_uncertainty+mag_uncertainty)/2

        return round(uncertainty+noise,3)