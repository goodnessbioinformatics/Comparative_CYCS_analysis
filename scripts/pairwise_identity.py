from Bio import AlignIO
import csv

alignment = AlignIO.read("results/alignments/cycs_alignment.aln", "clustal")

standard_aa = set("ACDEFGHIKLMNPQRSTVWY")

results = []

for i in range(len(alignment)):

    for j in range(i + 1, len(alignment)):

        seq1 = str(alignment[i].seq)
        seq2 = str(alignment[j].seq)

        identical = 0
        compared = 0

        for aa1, aa2 in zip(seq1, seq2):

            if aa1 in standard_aa and aa2 in standard_aa:

                compared += 1

                if aa1 == aa2:
                    identical += 1

        differences = compared - identical

        identity = (identical / compared) * 100

        results.append({
            "Species 1": alignment[i].id,
            "Species 2": alignment[j].id,
            "Identical positions": identical,
            "Compared positions": compared,
            "Differences": differences,
            "Pairwise identity (%)": round(identity, 2)
        })

with open(
    "results/tables/pairwise_identity_details.csv",
    "w",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Species 1",
            "Species 2",
            "Identical positions",
            "Compared positions",
            "Differences",
            "Pairwise identity (%)"
        ]
    )

    writer.writeheader()
    writer.writerows(results)