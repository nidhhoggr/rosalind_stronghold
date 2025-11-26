from collections import Counter
from utils import Utils

util = Utils()

dna = util.txt_file_to_str('rosalind_dna.txt')

dna_counts = Counter(dna)

print(dna_counts)

util.write_answer(f"{dna_counts['A']} {dna_counts['C']} {dna_counts['G']} {dna_counts['T']}", "answer")