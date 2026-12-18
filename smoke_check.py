import csv
import sys

actual_path = sys.argv[1]
expected_path = sys.argv[2]

try:
  with open(actual_path) as f_act, open(expected_path) as f_exp:
    actual = list(csv.reader(f_act))
    expected = list(csv.reader(f_exp))
except FileNotFoundError:
  print("FAIL: file not found:", actual_path)
  sys.exit(1)

if actual != expected:
  print("FAIL: output mismatch")
  print("Expected:", expected)
  print("Actual:", actual)
  sys.exit(1)

print("Smoke test passed")
