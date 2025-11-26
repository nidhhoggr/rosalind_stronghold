import os

class Utils:
    def __init__(self):
        self.data_dir = os.path.join(os.path.dirname(__file__), 'data')
        self.answers_dir = os.path.join(os.path.dirname(__file__), 'data')

    def txt_file_to_str(self, filename: str, use_data_dir=True) -> str:
        filepath = filename
        if use_data_dir: 
            filepath = os.path.join(self.data_dir, filename)
        s = ''
        with open(filepath, 'r') as f:
            s = f.read()
            return s.strip()
        
    def write_answer(self, answer: str, out_file:str, use_answer_dir = True):
        filepath = out_file
        if use_answer_dir:
            filepath = os.path.join(self.answers_dir, out_file)
        with open(filepath, 'w+') as f:
            f.write(answer)