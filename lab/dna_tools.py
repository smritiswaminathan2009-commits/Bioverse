#Function that calculates DNA length
def dna_length(sequence):
    return len(sequence)

def nucleotide_count(sequence):

#Calculate counts of each DNA base

    a_count=sequence.count("A")
    t_count=sequence.count("T")
    g_count=sequence.count("G")
    c_count=sequence.count("C")

#Display nucleotide composition
    return {"A": a_count, "T": t_count, "G": g_count, "C": c_count}

#Function to calculate GC content percentage
def gc_content(sequence):

    g_count=sequence.count("G")
    c_count=sequence.count("C")

    length=len(sequence)

    gc_percentage= ((g_count+c_count)/length)*100

    return gc_percentage

def complement(sequence):
    result=""
    for base in sequence:
        if base=="A":
            result+="T"
        elif base=="T":
            result+="A"
        elif base=="C":
            result+="G"
        elif base=="G":
            result+="C"
    return result         

#Get dna sequence from user
dna=input("Enter DNA sequence:").upper()

#Check if every character entered is valid 
for base in dna:
    if base not in "ATGC":
        print("Invalid DNA sequence!")
        exit()

#Calculate the dna
length=dna_length(dna)
gc=gc_content(dna)

print("GC content:",round(gc,2),"%")
print("DNA Sequence:",dna)
print("DNA Length",length)
