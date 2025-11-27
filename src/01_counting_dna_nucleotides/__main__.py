from collections import Counter
from pathlib import Path
from utils import utils_file

util = utils_file.Utils()

file_path = Path(__file__).resolve()

dna = util.txt_file_to_str(f"{file_path.parent}/data/rosalind_dna.txt")

dna_counts = Counter(dna)

print(dna_counts)

util.write_answer(f"{dna_counts['A']} {dna_counts['C']} {dna_counts['G']} {dna_counts['T']}", f"{file_path.parent}/data/answer")
