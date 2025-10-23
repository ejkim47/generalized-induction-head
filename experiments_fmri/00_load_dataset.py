"""
Get data from openneuro.
"""
import os, sys
import argparse

from deep_fmri.encoding.config import DATA_DIR

if __name__ == "__main__":
	parser = argparse.ArgumentParser()
	parser.add_argument("-download_preprocess", action="store_true",
						help="download data to disk. If true downloads all preprocessed data.")
					
	args = parser.parse_args()
	globals().update(args.__dict__)

	data_dir = DATA_DIR
	if not os.path.isdir(data_dir):               
		os.system(f"mkdir {data_dir}")
	
	print(f"Data will be downloaded to {data_dir}/ds003020")
	os.chdir(data_dir)
	os.system("datalad clone https://github.com/OpenNeuroDatasets/ds003020")
	if args.download_preprocess == True:
		os.chdir("ds003020")
		os.system("datalad get derivative")
