import subprocess,sys
def test_examples_pass():
    assert subprocess.run([sys.executable,"provenance_check.py","examples"]).returncode==0
