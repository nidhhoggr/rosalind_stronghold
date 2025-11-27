from collections import Counter
from pathlib import Path
from utils import utils_file

util = utils_file.Utils()

file_path = Path(__file__).resolve()

dna = util.txt_file_to_str(f"{file_path.parent}/data/rosalind_rna.txt")

rna_transcribed = dna.replace("T", "U")

print(rna_transcribed)

util.write_answer(rna_transcribed, f"{file_path.parent}/data/answer")
