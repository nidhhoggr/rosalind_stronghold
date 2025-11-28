from collections import Counter
from pathlib import Path
from utils import utils_file
import string

util = utils_file.Utils()

file_path = Path(__file__).resolve()

strand = util.txt_file_to_str(f"{file_path.parent}/data/rosalind_revc.txt")

strand_reversed = strand[::-1]

encode_table = str.maketrans("ACGT","TGCA")

strand_complement = strand_reversed.translate(encode_table)

print(strand_complement)

util.write_answer(strand_complement, f"{file_path.parent}/data/answer")
