# Made by Minesian

# tables
tcodons = {
    "UUU": "Phe", "CUU": "Leu", "AUU": "Ile", "GUU": "Val",
    "UUC": "Phe", "CUC": "Leu", "AUC": "Ile", "GUC": "Val",
    "UUA": "Leu", "CUA": "Leu", "AUA": "Ile", "GUA": "Val",
    "UUG": "Leu", "CUG": "Leu", "AUG": "Met", "GUG": "Val",
    "UCU": "Ser", "CCU": "Pro", "ACU": "Thr", "GCU": "Ala",
    "UCC": "Ser", "CCC": "Pro", "ACC": "Thr", "GCC": "Ala",
    "UCA": "Ser", "CCA": "Pro", "ACA": "Thr", "GCA": "Ala",
    "UCG": "Ser", "CCG": "Pro", "ACG": "Thr", "GCG": "Ala",
    "UAU": "Tyr", "CAU": "His", "AAU": "Asn", "GAU": "Asp",
    "UAC": "Tyr", "CAC": "His", "AAC": "Asn", "GAC": "Asp",
    "UAA": "   ", "CAA": "Gln", "AAA": "Lys", "GAA": "Glu",
    "UAG": "   ", "CAG": "Gln", "AAG": "Lys", "GAG": "Glu",
    "UGU": "Cys", "CGU": "Arg", "AGU": "Ser", "GGU": "Gly",
    "UGC": "Cys", "CGC": "Arg", "AGC": "Ser", "GGC": "Gly",
    "UGA": "   ", "CGA": "Arg", "AGA": "Arg", "GGA": "Gly",
    "UGG": "Trp", "CGG": "Arg", "AGG": "Arg", "GGG": "Gly",
}

ucodons = {
    "UUU": "F", "CUU": "L", "AUU": "I", "GUU": "V",
    "UUC": "F", "CUC": "L", "AUC": "I", "GUC": "V",
    "UUA": "L", "CUA": "L", "AUA": "I", "GUA": "V",
    "UUG": "L", "CUG": "L", "AUG": "M", "GUG": "V",
    "UCU": "S", "CCU": "P", "ACU": "T", "GCU": "A",
    "UCC": "S", "CCC": "P", "ACC": "T", "GCC": "A",
    "UCA": "S", "CCA": "P", "ACA": "T", "GCA": "A",
    "UCG": "S", "CCG": "P", "ACG": "T", "GCG": "A",
    "UAU": "Y", "CAU": "H", "AAU": "N", "GAU": "D",
    "UAC": "Y", "CAC": "H", "AAC": "N", "GAC": "D",
    "UAA": " ", "CAA": "Q", "AAA": "K", "GAA": "E",
    "UAG": " ", "CAG": "Q", "AAG": "K", "GAG": "E",
    "UGU": "C", "CGU": "R", "AGU": "S", "GGU": "G",
    "UGC": "C", "CGC": "R", "AGC": "S", "GGC": "G",
    "UGA": " ", "CGA": "R", "AGA": "R", "GGA": "G",
    "UGG": "W", "CGG": "R", "AGG": "R", "GGG": "G",
}


def rna_aa():

    codonsize = 3

    rnaseq = input("RNA sequence: ").upper()
    nnuc = len(rnaseq) - (len(rnaseq) % 3)

    nucleos = set("AUGC")
    valid = set(rnaseq).issubset(nucleos)

    aaseq = []

    # invalid nucleotides
    if not valid:
        print("RNA sequence has invalid nucleotides.")
        return

    else:
        abbreviation = input("Should the amino acids have one or three letter abbreviations? (1/3): ")

        # 1 letter amino acid abbreviation sequence
        if abbreviation == "1":
            for i in range(0, nnuc, codonsize):

                codon = rnaseq[i : i + codonsize]

                if codon in ucodons:
                    aaseq.append(ucodons[codon])

                if ucodons[codon] == " ":
                    break

        # 3 letter amino acid abbreviation sequence
        elif abbreviation == "3":

            for i in range(0, nnuc, codonsize):

                codon = rnaseq[i : i + codonsize]

                if codon in tcodons:
                    aaseq.append(tcodons[codon])

                if tcodons[codon] == "   ":
                    break

        else:
            print("Invalid input.")
            return

        hyphens = input("Put hyphens between the amino acids? (y/n): ").lower()

        if hyphens == "y":
            if (len(rnaseq) % 3) != 0:
                return f"""{'-'.join(aaseq)}
{(len(rnaseq) % 3)} trailing bases did not make a complete codon."""
            else:
                return "-".join(aaseq)

        #hyphens and trailing bases
        elif hyphens == "n":
            if (len(rnaseq) % 3) != 0:
                return f"""{''.join(aaseq)}
{(len(rnaseq) % 3)} trailing bases did not make a complete codon."""
            
            else:
                return "".join(aaseq)

        else:
            print("Invalid input.")

    
#replay
running = True

while running:

    sequence = rna_aa()
    if sequence is not None:
        print(f"Amino acid sequence: {sequence}")

    while True:
        again = input("Replay? (y/n): ").lower()
        if again == "y":
            break

        if again == "n":
            running = False
            print("Done.")
            break

        else:  
            print("Invalid input. Please enter 'y' or 'n'.")
