import matplotlib.pyplot as plt

def count_nucleotides(sequence):
    sequence = sequence.upper()
    counts = {
        'A': sequence.count('A'),
        'T': sequence.count('T'),
        'G': sequence.count('G'),
        'C': sequence.count('C')
    }
    return counts

def gc_content(sequence):
    sequence = sequence.upper()
    g = sequence.count('G')
    c = sequence.count('C')
    gc = (g + c) / len(sequence) * 100
    return round(gc, 2)

def complement_strand(sequence):
    pair = {'A':'T', 'T':'A', 'G':'C', 'C':'G'}
    sequence = sequence.upper()
    return ''.join([pair[base] for base in sequence])

def find_motif(sequence, motif):
    sequence = sequence.upper()
    motif = motif.upper()
    positions = []
    start = 0
    while True:
        pos = sequence.find(motif, start)
        if pos == -1:
            break
        positions.append(pos + 1)
        start = pos + 1
    return positions

def plot_nucleotides(counts, sequence_name="DNA Sequence"):
    bases  = list(counts.keys())
    values = list(counts.values())
    colors = ['#5DCAA5', '#F0997B', '#7F77DD', '#FAC775']
    plt.figure(figsize=(8, 5))
    plt.bar(bases, values, color=colors, width=0.5)
    plt.title(f"Nucleotide Counts — {sequence_name}")
    plt.xlabel("Nucleotide Base")
    plt.ylabel("Count")
    for i, val in enumerate(values):
        plt.text(i, val + 0.1, str(val), ha='center', fontweight='bold')
    plt.tight_layout()
    plt.savefig("nucleotide_chart.png")
    plt.show()
    print("Chart saved as nucleotide_chart.png")

def main():
    print("================================")
    print("   DNA Sequence Analyzer v1.0   ")
    print("================================")

    seq = input("\nEnter a DNA sequence (A/T/G/C): ").strip().upper()
    valid = set('ATGC')

    if not all(base in valid for base in seq):
        print("Error: sequence contains invalid characters!")
        return

    motif = input("Enter a motif to search (e.g. ATG): ").strip().upper()

    counts    = count_nucleotides(seq)
    gc        = gc_content(seq)
    comp      = complement_strand(seq)
    positions = find_motif(seq, motif)

    print(f"\n--- Results ---")
    print(f"Length     : {len(seq)} bases")
    print(f"GC content : {gc}%")
    print(f"Counts     : {counts}")
    print(f"Complement : {comp}")
    print(f"'{motif}' at : {positions}")

    plot_nucleotides(counts)

if __name__ == "__main__":
    main()      




    