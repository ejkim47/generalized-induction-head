# Mech LM

The code for fMRI experiments is heavily borrowed from [deep-fMRI-dataset](https://github.com/HuthLab/deep-fMRI-dataset/tree/master).

### Setup
- Download pre-built indexes from [Infini-gram Project Page](https://infini-gram.io/pkg_doc.html) and set path `alm/config.py` to point to the correct directories to store indexes


## Deep-fMRI Experiments
Code accompanying Induction-Gram experiments on an fMRI dataset found at [openneuro](https://openneuro.org/datasets/ds003020).

### Downloading Data

First datalad needs to be installed which can be done with:
`sudo apt get install datalad`

Then, to automatically download the preprocessed data
```
$ python experiments_fmri/00_load_dataset.py -download_preprocess
```

This function will use [datalad](https://github.com/datalad/datalad) to download the preprocessed data as well as feature spaces needed for fitting [semantic encoding models](https://www.nature.com/articles/nature17637). It will download ~20gb of data. If you choose to change the default location of the data, make sure to update the `config.py` file with the new location.

To download the raw data you can use:

```
$ datalad clone https://github.com/OpenNeuroDatasets/ds003020.git

$ datalad get ds003020
```

### Prepare Infini-Gram Indexes

Please refer to [Infini-gram Project Page](https://infini-gram.io/pkg_doc.html) to build Infini-Gram.
Save local indexes in `INFINIGRAM_INDEX_PATH` (set in `alm/config.py`).
Save file name of local indexes in `INFINIGRAM_INDEX_FILE_NAME_GPT2` (the model that uses GPT2 tokenizer) and `INFINIGRAM_INDEX_FILE_NAME_LLAMA2` (the model that uses LLaMA2 tokenizer) (set in `experiments_fmri/config.py`).


### Fitting Models

The basic functionality for fitting encoding models can be found the script `encoding.py`, which takes a series of arguments such as subject id, feature space to use, list of training stimuli, etc. 

It will automatically use the preprocessed data from the location that get_data saves the data to. 

To run any of the Induction-Gram experiments on a given subject you must first run the `experiments_fmri/01_encoding_save_presp.py` script to save the top 100 principal components of the responses of a specific subject from the loaded dataset. For example, to save the PCA components for a subject (`UTS03`) you can run:

```
$ python experiments_fmri/01_encoding_save_presp.py --subject UTS03
```

Then, to fit any encoding model (`GIM-matching`) for one subject (`UTS03`) and test it on held-out data by using the top 900 principle components of the response vectors and the top 80% of matches for induction, you can run:

```
$ python experiments_fmri/02_encoding.py --subject UTS03 --feature GIM-matching --x 900 --k 0.8
```
Features include: GIM-matching, infinigram-matching, random-matching, naive-ngram-matching, llama-blackbox-encoding, and eng1000.

For the eng1000 feature, the x and k parameters are not needed. 

For the llama feature, k specifies the context window size. 

For all induction matching features, x represents the number of principal components to compress the infinigram vectors, and k represents the top k proportion of words to consider for induction matches. Refer to `deep_fmri/encoding/feature_spaces.py` for more details on all encoding models.

The other optional parameters that encoding.py takes such as sessions, ndelays, single_alpha allow the user to change the amount of data and regularization aspects of the linear regression used. 

This function will then save model performance metrics and model weights as numpy arrays.

### Voxelwise Encoding Model Tutorials

For more information about fitting voxelwise encoding models:
- This [repo](https://github.com/HuthLab/speechmodeltutorial) has a tutorial for fitting semantic encoding models
- Additionally, this [repo](https://github.com/gallantlab/voxelwise_tutorials) has a wide selection of tutorials to fit encoding models


## Note
