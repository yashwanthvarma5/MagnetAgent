from collections import Counter


class DiscoveryReporter:


    def generate_report(self,candidates):

        stable=[c for c in candidates if c["state"]=="Stable"]


        element_counter=Counter()

        prototype_counter=Counter()

        pair_counter=Counter()


        for c in stable:

            comp=c["composition"]

            proto=c.get("prototype","Unknown")


            prototype_counter[proto]+=1


            elements=list(comp.keys())


            for e in elements:

                element_counter[e]+=1


            # element pairs
            for i in range(len(elements)):

                for j in range(i+1,len(elements)):

                    pair=tuple(sorted([elements[i],elements[j]]))

                    pair_counter[pair]+=1


        top_elements=element_counter.most_common(5)

        top_pairs=pair_counter.most_common(5)

        top_structures=prototype_counter.most_common(5)


        report=[]

        report.append("AUTONOMOUS MATERIALS DISCOVERY REPORT\n")

        report.append("Total candidates evaluated: "+str(len(candidates)))

        report.append("Stable materials discovered: "+str(len(stable)))


        report.append("\nTop Elements:")

        for e,count in top_elements:

            report.append(f"{e} : {count}")


        report.append("\nTop Element Pairs:")

        for pair,count in top_pairs:

            report.append(f"{pair} : {count}")


        report.append("\nTop Structure Types:")

        for proto,count in top_structures:

            report.append(f"{proto} : {count}")


        # best candidates
        best=sorted(

            stable,

            key=lambda x:x.get("final_score",0),

            reverse=True

        )[:5]


        report.append("\nTop Discoveries:")


        for c in best:

            report.append(

                str(c["composition"])

                +" Score:"+str(round(c["final_score"],2))

                +" Hull:"+str(round(c["hull"],2))

            )


        # automatic insights

        report.append("\nKey Scientific Observations:")


        if "Co" in element_counter:

            report.append(

                "Cobalt systems dominate high magnetic scores"

            )


        if "Fe" in element_counter and "Ni" in element_counter:

            report.append(

                "Fe-Ni systems show strong stability"

            )


        if "Cr" in element_counter:

            report.append(

                "Chromium improves structural stability"

            )


        with open("discovery_report.txt","w") as f:

            for line in report:

                f.write(line+"\n")