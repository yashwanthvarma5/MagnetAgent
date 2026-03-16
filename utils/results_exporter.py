import csv


class ResultsExporter:

    def export(self,candidates):

        with open("results.csv","w",newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                "composition",
                "hull",
                "magnetic",
                "score",
                "state"
            ])

            for c in candidates:

                writer.writerow([
                    str(c["composition"]),
                    c.get("hull"),
                    c.get("magnetic_score"),
                    c.get("final_score"),
                    c.get("state")
                ])


    def export_top(self,candidates):

        top = sorted(
            candidates,
            key=lambda x: x.get("final_score",0),
            reverse=True
        )[:20]


        with open("top_candidates.csv","w",newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                "composition",
                "hull",
                "magnetic",
                "score"
            ])

            for c in top:

                writer.writerow([
                    str(c["composition"]),
                    c.get("hull"),
                    c.get("magnetic_score"),
                    c.get("final_score")
                ])