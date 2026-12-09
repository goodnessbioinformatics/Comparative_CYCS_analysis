# Comparative Sequence Analysis of Cytochrome c (CYCS)

## Project Background

Cytochrome c is a small, highly conserved protein found in the mitochondria of eukaryotic cells. It plays an essential role in cellular respiration, particularly in the mitochondrial electron transport chain, where it transfers electrons from **Complex III (cytochrome bc1 complex) to Complex IV (cytochrome c oxidase)**. This electron transfer contributes to oxidative phosphorylation, the process through which cells generate energy in the form of ATP.

Beyond its role in energy production, cytochrome c is also involved in **programmed cell death (apoptosis)**. When released from the mitochondria into the cytoplasm, it contributes to apoptosome formation and the activation of downstream caspases, initiating a pathway that leads to programmed cell death.

The important roles of cytochrome c in cellular respiration and apoptosis make it an interesting subject for comparative sequence analysis. Its conservation across different organisms reflects the importance of maintaining its biological functions, while variations in its amino acid sequence provide an opportunity to investigate protein evolution and sequence diversity.

## Project Aim

This project aimed to investigate the evolutionary conservation and sequence variation of cytochrome c across selected vertebrate species by comparing their protein sequences.

Using Python, Biopython, NCBI sequence databases, and multiple sequence alignment tools, the project examined similarities and differences in the protein sequences, identified conserved and variable amino acid positions, and explored the biological significance of these observations.

## Research Question

How conserved is cytochrome c across selected species, and what can similarities and differences in their amino acid sequences reveal about its evolution?

## Project Objectives

- Retrieve cytochrome c protein sequences from selected organisms using NCBI.
- Compare the sequences using multiple sequence alignment.
- Identify conserved and variable amino acid positions.
- Examine sequence similarities and differences across species.
- Calculate pairwise sequence identity between selected species.
- Interpret the findings in the context of protein conservation and evolution.

## Species Investigated

The analysis included seven vertebrate species:

- Organism - Scientific name - Protein accession 

- Human - *Homo sapiens* - NP_061820.1 
- Chimpanzee - *Pan troglodytes* - NP_001065289.1 
- Rhesus macaque - *Macaca mulatta* - XP_028701782.1
- House mouse - *Mus musculus* - CAA25899.1 
- Norway rat - *Rattus norvegicus* - AAA21711.1 
- Chicken - *Gallus gallus* - NP_001385227.1 
- Zebrafish - *Danio rerio* - NP_001002068.1 

## Methodology

### 1. Sequence Retrieval

Cytochrome c protein sequences were retrieved from the National Center for Biotechnology Information (NCBI) database. The selected protein records were used as the input for comparative sequence analysis.

### 2. Multiple Sequence Alignment

The retrieved protein sequences were aligned using **Clustal Omega** to identify corresponding amino acid positions and examine similarities and differences across the selected species.

### 3. Alignment Visualization and Conservation Analysis

The resulting alignment was visualized using **Jalview**. Conservation, quality, and consensus annotations were examined to identify highly conserved regions and positions containing amino acid variation.

### 4. Pairwise Sequence Identity

Python and Biopython were used to process the multiple sequence alignment and calculate pairwise sequence identity between species.

The calculation considered positions where both sequences contained standard amino acids. Alignment gaps and non-standard residues were excluded from the pairwise comparison denominator.

### 5. Biological Interpretation

The findings were interpreted in relation to the known biological functions of cytochrome c and published research on its structural and functional conservation.

## Results and Key Findings

### 1. Amino Acid Conservation

The multiple sequence alignment contained **105 alignment positions** across the seven selected species.

Of these positions:

- **86 positions (81.9%)** were fully conserved across all seven species.
- **19 positions (18.1%)** were not fully conserved. These included amino acid substitutions and one alignment column containing a gap.

The fully conserved residues were extracted to produce a separate conserved-amino-acid sequence.

### 2. Pairwise Sequence Identity

Pairwise comparisons revealed high sequence similarity among several of the selected species.

Notable observations included:

- Human and chimpanzee cytochrome c sequences were identical in the supplied alignment.
- House mouse and Norway rat cytochrome c sequences were also identical.
- Other comparisons demonstrated varying degrees of sequence similarity across the selected vertebrates.

These findings complement the multiple sequence alignment by providing numerical measurements of similarity between individual species.

### 3. Biological Significance

The high proportion of fully conserved amino acid positions is consistent with the important roles of cytochrome c in mitochondrial electron transport and apoptosis.

The observed variations demonstrate that some amino acid substitutions have occurred among the selected species, although this analysis does not establish their individual effects on protein structure or function.

The findings were considered alongside published research discussing the structural and functional importance of conserved cytochrome c residues.

## Tools and Technologies

- **Python** – sequence comparison, calculation of pairwise identity, and data processing.
- **Biopython** – biological sequence manipulation and alignment processing.
- **NCBI** – source of protein sequence records and gene information.
- **Clustal Omega** – multiple sequence alignment.
- **Jalview** – alignment visualization and conservation, quality, and consensus annotations.

## Limitations

- The analysis was restricted to seven selected vertebrate species. Including a broader range of organisms could provide a more comprehensive understanding of cytochrome c conservation.
- The investigation focused on protein sequence comparisons and did not include experimental analysis of protein structure, stability, or biological activity.
- Sequence variation was identified, but the functional consequences of individual substitutions were not experimentally investigated.
- Pairwise sequence identity and multiple sequence alignment alone do not establish evolutionary relationships. A dedicated phylogenetic analysis would be required for more detailed evolutionary inference.
- Gene expression information was consulted as an additional resource but was not experimentally investigated or statistically analysed in this project.

## Conclusion

This project demonstrated substantial conservation of cytochrome c across seven selected vertebrate species, with 86 of 105 alignment positions (approximately 81.9%) fully conserved.

The analysis provided an opportunity to investigate how protein sequences can be compared computationally, identify conserved and variable amino acid positions, and interpret sequence similarities in relation to biological function and evolution.

Through this project, I developed practical experience in sequence retrieval, multiple sequence alignment, conservation analysis, pairwise sequence identity calculations, and biological interpretation using bioinformatics tools.

The project also strengthened my appreciation of how computational approaches can be used to investigate genetic and molecular similarities across organisms.

## Further Reading and Resources

Students interested in exploring cytochrome c beyond the scope of this project may find the following resources useful:

- **NCBI Gene – Human CYCS (Gene ID: 54205):** Information about the genomic location, transcripts, protein products, and expression of the human CYCS gene.  
  https://www.ncbi.nlm.nih.gov/gene/54205/

- **Bgee – Rhesus macaque CYCS:** Gene expression information for cytochrome c in *Macaca mulatta*.  
  https://www.bgee.org/gene/ENSMMUG00000051205

- **Zaidi et al. (2014):** *The Role of Key Residues in Structure, Function, and Stability of Cytochrome-c