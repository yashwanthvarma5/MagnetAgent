import random

from agents.proposal_agent import ProposalAgent
from agents.fast_filter_agent import FastFilterAgent
from agents.magnetic_agent import MagneticAgent
from agents.scoring_agent import ScoringAgent
from agents.coordinator_agent import CoordinatorAgent
from agents.active_learning_agent import ActiveLearningAgent

from pipeline.evaluation_pipeline import EvaluationPipeline

from utils.pareto import ParetoSelector
from memory.database import CandidateDatabase
from utils.analytics import Analytics

proposal=ProposalAgent()

fast_filter=FastFilterAgent()

magnetic=MagneticAgent()

scoring=ScoringAgent()

coordinator=CoordinatorAgent()

active_agent=ActiveLearningAgent()


pipeline=EvaluationPipeline(

    fast_filter,
    magnetic,
    scoring

)


pareto=ParetoSelector()

db=CandidateDatabase()

analytics=Analytics()


all_candidates=[]


for iteration in range(3):

    print(f"\n=== Iteration {iteration+1} ===")


    iteration_candidates=[]


    for i in range(30):

        composition=proposal.propose()


        # V11 active learning bias
        composition=active_agent.bias_composition(

            composition

        )


        candidate={

            "composition":composition,

    "penalties":0,

    "magnetic_score":0

        }


        candidate=pipeline.evaluate(candidate)


        iteration_candidates.append(candidate)

        all_candidates.append(candidate)


        print(

            composition,
            candidate.get("structure",""),
            candidate.get("stability_label",""),
            "Hull:",round(candidate.get("hull_distance",0),2),
            "Mag:",candidate.get("magnetic_score",0),
            "Score:",candidate.get("final_score",0)

        )


    print("\n=== Coordinator Learning ===")

    coordinator.learn(iteration_candidates)


    active_agent.learn(iteration_candidates)


    top=coordinator.top_candidates()


    print("\nTop candidates:")

    for t in top:

        print(

            t["composition"],
            "Score:",
            t["final_score"],
            "Hull:",
            round(t["hull_distance"],2)

        )


frontier=pareto.get_frontier(all_candidates)


db.export(all_candidates)

analytics.run(all_candidates)

analytics.discovery_report(all_candidates)

analytics.pareto_report(frontier)

analytics.explain(all_candidates)


print("\nResults exported")
print("results.csv created")
print("top_candidates.csv created")
print("analytics plots created")
print("discovery_report.txt created")
print("pareto_frontier.txt created")
print("explanations.txt created")