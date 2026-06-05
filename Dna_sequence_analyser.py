from collections import Counter

def analyze_dna(sequence):
    sequence = sequence.upper()

    valid_bases = {'A', 'T', 'G', 'C'}

    if not set(sequence).issubset(valid_bases):
        return "Invalid DNA sequence."

    length = len(sequence)

    counts = Counter(sequence)

    gc_content = ((counts['G'] + counts['C']) / length) * 100

    complement_map = str.maketrans("ATGC", "TACG")
    complement = sequence.translate(complement_map)

    reverse = sequence[::-1]

    reverse_complement = reverse.translate(complement_map)

    return {
        "Length": length,
        "A": counts['A'],
        "T": counts['T'],
        "G": counts['G'],
        "C": counts['C'],
        "GC Content (%)": round(gc_content, 2),
        "Complement": complement,
        "Reverse": reverse,
        "Reverse Complement": reverse_complement
    }


dna = input("Enter DNA sequence: ")

result = analyze_dna(dna)

print(result)