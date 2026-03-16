import sqlite3
import json
import csv


class CandidateDatabase:

    def __init__(self):

        self.conn=sqlite3.connect("candidates.db")

        self.create_table()


    def create_table(self):

        self.conn.execute(

        """
        CREATE TABLE IF NOT EXISTS candidates(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        composition TEXT,

        hull REAL,

        magnetic REAL,

        score REAL

        )
        """

        )


    def store(self,candidate):

        composition=json.dumps(

            candidate.get("composition",{})

        )


        hull=candidate.get("hull_distance",0)

        magnetic=candidate.get("magnetic_score",0)

        score=candidate.get("final_score",0)


        self.conn.execute(

        """
        INSERT INTO candidates(

        composition,
        hull,
        magnetic,
        score

        )

        VALUES(?,?,?,?)
        """,

        (

            composition,
            hull,
            magnetic,
            score

        )

        )


        self.conn.commit()



    def export(self,candidates):

        with open("results.csv","w",newline="") as f:

            writer=csv.writer(f)


            writer.writerow([

                "composition",
                "hull",
                "magnetic",
                "score"

            ])


            for c in candidates:

                writer.writerow([

                    c.get("composition"),
                    c.get("hull_distance"),
                    c.get("magnetic_score"),
                    c.get("final_score")

                ])


        top=sorted(

            candidates,

            key=lambda x:x.get("final_score",0),

            reverse=True

        )[:20]


        with open("top_candidates.csv","w",newline="") as f:

            writer=csv.writer(f)


            writer.writerow([

                "composition",
                "hull",
                "magnetic",
                "score"

            ])


            for c in top:

                writer.writerow([

                    c.get("composition"),
                    c.get("hull_distance"),
                    c.get("magnetic_score"),
                    c.get("final_score")

                ])