import pytest
from src.agent import AIAgent
from src.exceptions import AgentInputError

@pytest.fixture
def agent():
    return AIAgent(name="TestAgent")

def test_valid_input_positive(agent):
    """Test standard valid input with positive sentiment."""
    text = "This is a great and awesome project!"
    result = agent.process(text)
    
    assert result["status"] == "success"
    assert result["agent_name"] == "TestAgent"
    assert "classification" in result
    assert result["classification"]["sentiment"] == "positive"

def test_valid_input_neutral(agent):
    """Test standard valid input with no distinct sentiment keywords."""
    text = "The sky is blue today."
    result = agent.process(text)
    
    assert result["status"] == "success"
    assert result["classification"]["sentiment"] == "neutral"

def test_invalid_input_empty(agent):
    """Test empty string raises appropriate exception."""
    with pytest.raises(AgentInputError, match="Input string cannot be empty."):
        agent.process("   ")

def test_invalid_input_type(agent):
    """Test integer input raises appropriate exception."""
    with pytest.raises(AgentInputError, match="Input must be a string."):
        agent.process(12345)

def test_edge_case_long_string(agent):
    """Test very long string processing without crashing."""
    text = "awful " * 10000  # 60,000 chars
    result = agent.process(text)
    
    assert result["status"] == "success"
    assert result["input_length"] == 60000
    assert result["classification"]["sentiment"] == "negative"
