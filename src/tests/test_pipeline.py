import pytest
from hypothesis import given, strategies as st
from src.analyzer import analyze_data
from src.optimizer import propose_optimizations

@given(st.lists(st.text()))
def test_analyze_data_resilience(data):
    """Verifica que el pipeline de NLP jamás colapse ante cadenas caóticas o vacías."""
    issues = analyze_data(data)
    assert isinstance(issues, dict)
    assert all(isinstance(k, str) and isinstance(v, int) for k, v in issues.items())

@given(st.dictionaries(st.text(), st.integers(min_value=-1000, max_value=100000)))
def test_propose_optimizations_logic(issues):
    """Valida la consistencia del generador de propuestas bajo cualquier espectro numérico."""
    optimizations = propose_optimizations(issues)
    assert isinstance(optimizations, list)
    
    for loc, count in issues.items():
        expected_msg = f"Aumentar la frecuencia de buses en {loc}"
        if count > 5:
            assert expected_msg in optimizations
        else:
            assert expected_msg not in optimizations