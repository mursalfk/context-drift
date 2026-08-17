# tools/run_classify.py
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from guard.classify import classify_file

samples_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "samples")
for name in sorted(os.listdir(samples_dir)):
    result = classify_file(os.path.join(samples_dir, name))
    print(f"  {result['level']:12} {name:30} ({', '.join(result['reasons'])})")