import sys
import os
# Add the parent directory to python path so that app can be imported
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import train_and_evaluate

def test_train_and_evaluate():
    results = train_and_evaluate()
    
    # Assert that all expected metrics are returned
    assert "r2_score" in results
    assert "rmse" in results
    assert "sample_prediction" in results
    
    # Assert that metrics are of correct type
    assert isinstance(results["r2_score"], float)
    assert isinstance(results["rmse"], float)
    assert isinstance(results["sample_prediction"], float)
    
    # Assert that they are reasonable values
    assert -1.0 <= results["r2_score"] <= 1.0
    assert results["rmse"] > 0
    assert 0 <= results["sample_prediction"] <= 10
