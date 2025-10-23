import os
from os.path import join, dirname

REPO_DIR = dirname(dirname(os.path.abspath(__file__)))

if 'FMRI_DIR' in os.environ:
    FMRI_DIR = os.environ['FMRI_DIR']
else:
    FMRI_DIR = REPO_DIR

EM_DATA_DIR = join(REPO_DIR, 'em_data')
DATA_DIR = join(FMRI_DIR, 'data')
SAVE_DIR = join(FMRI_DIR, 'features')

INFINIGRAM_INDEX_FILE_NAME_GPT2 = "hf_openwebtext_gpt2"
INFINIGRAM_INDEX_FILE_NAME_LLAMA2 = "hf_openwebtext_llama2"

DISTILLED_INFINIGRAM_INDEX_FILE_NAME_GPT2 = ""
DISTILLED_INFINIGRAM_INDEX_FILE_NAME_LLAMA2 = ""
