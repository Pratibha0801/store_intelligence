import os

def test_pipeline_directory_structure():
    assert os.path.exists("pipeline/detect.py")
    assert os.path.exists("pipeline/emit.py")