import argparse
import sys
print(sys.argv)
parser = argparse.ArgumentParser()
parser.add_argument("--path", nargs="+", required=True, help="File to load (.txt, .json, .csv)")
args = parser.parse_args()

print(args.path)