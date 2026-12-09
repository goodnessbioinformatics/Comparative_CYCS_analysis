from Bio import SeqIO, Entrez

Entrez.email = "Isiekwenagbgoodness@gmail.com"

with Entrez.efetch(
    id = "NP_061820",
    db = "protein",
    rettmode = "text",
    rettype = "fasta"
) as homo_sapiens_CYCS:
    cytochrome_C_humans = SeqIO.read(homo_sapiens_CYCS, "fasta")
    SeqIO.write(cytochrome_C_humans, "data/raw/human_cycs.fasta", "fasta")


with Entrez.efetch(
    id ="NP_001065289",
    db = "protein",
    retmode = "text",
    rettype = "fasta"
) as pan_troglodytes_CYCS:
    cytochrome_C_chimpanzee = SeqIO.read(pan_troglodytes_CYCS, "fasta")
    SeqIO.write(cytochrome_C_chimpanzee, "data/raw/chimpanzee_cycs.fasta", "fasta")

with Entrez.efetch(
    id ="XP_028701782",
    db = "protein",
    retmode = "text",
    rettype = "fasta"
) as macaca_mulatta_CYCS:
    cytochrome_C_rhesus_macaque = SeqIO.read(macaca_mulatta_CYCS, "fasta")
    SeqIO.write(cytochrome_C_rhesus_macaque, "data/raw/rhesus_macaque_cycs.fasta", "fasta")

with Entrez.efetch(
    id ="CAA25899",
    db = "protein",
    retmode = "text",
    rettype = "fasta"
) as mus_musculus_CYCS:
    cytochrome_C_house_mouse = SeqIO.read(mus_musculus_CYCS, "fasta")
    SeqIO.write(cytochrome_C_house_mouse, "data/raw/housemouse_cycs.fasta", "fasta")

with Entrez.efetch(
    id ="AAA21711",
    db = "protein",
    retmode = "text",
    rettype = "fasta"
) as rattus_norvegicus_CYCS:
    cytochrome_C_norway_rat = SeqIO.read(rattus_norvegicus_CYCS, "fasta")
    SeqIO.write(cytochrome_C_norway_rat, "data/raw/norway_rat_cycs.fasta", "fasta")

with Entrez.efetch(
    id ="NP_001385227",
    db = "protein",
    retmode = "text",
    rettype = "fasta"
) as gallus_gallus_CYCS:
    cytochrome_C_chicken = SeqIO.read(gallus_gallus_CYCS, "fasta")
    SeqIO.write(cytochrome_C_chicken, "data/raw/chicken_cycs.fasta", "fasta")

with Entrez.efetch(
    id ="NP_001002068",
    db = "protein",
    retmode = "text",
    rettype = "fasta"
) as danio_rerio_CYCS:
    cytochrome_C_zebrafish = SeqIO.read(danio_rerio_CYCS, "fasta")
    SeqIO.write(cytochrome_C_zebrafish, "data/raw/zebrafish_cycs.fasta", "fasta")

