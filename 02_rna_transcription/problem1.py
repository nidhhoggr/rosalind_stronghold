from collections import Counter
from utils import Utils

util = Utils()

dna = util.txt_file_to_str('rosalind_rna.txt')

rna_transcribed = dna.replace("T", "U")

util.write_answer(rna_transcribed, "answer")
