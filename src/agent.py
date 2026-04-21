import logging
import os
import time
from typing import Dict, Any
from src.exceptions import AgentInputError, AgentProcessingError

# Configure logging
LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, 'agent.log')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

class AIAgent:
    """
    A class-based AI Agent that performs robust text classification (mocked for local execution).
    """
    def __init__(self, name: str = "SentimentAgent"):
        self.name = name
        self.logger = logging.getLogger(self.name)
        self.logger.info(f"Agent '{self.name}' initialized successfully.")

    def validate_input(self, text: Any) -> None:
        """
        Validates the input text.
        
        Args:
            text (Any): The input to validate.
        
        Raises:
            AgentInputError: If the input is not a string or is empty.
        """
        if not isinstance(text, str):
            self.logger.error(f"Invalid input type: {type(text)}")
            raise AgentInputError("Input must be a string.")
        
        if not text.strip():
            self.logger.error("Empty input provided.")
            raise AgentInputError("Input string cannot be empty.")

    def inference(self, text: str) -> Dict[str, Any]:
        """
        Mocks a machine learning model inference step.
        Determines sentiment based on simple keyword matching.
        """
        self.logger.info(f"Running inference on text length {len(text)}...")
        
        # Simulate local compute delay
        time.sleep(0.5)
        
        positive_keywords = ['good', 'great', 'awesome', 'excellent', 'happy', 'success']
        negative_keywords = ['bad', 'terrible', 'awful', 'sad', 'failure', 'worst']
        
        text_lower = text.lower()
        
        pos_count = sum(1 for word in positive_keywords if word in text_lower)
        neg_count = sum(1 for word in negative_keywords if word in text_lower)
        
        # Basic confidence score logic
        total_matches = pos_count + neg_count
        if total_matches == 0:
            sentiment = "neutral"
            confidence = 0.5
        elif pos_count > neg_count:
            sentiment = "positive"
            confidence = min(1.0, 0.5 + (pos_count / (total_matches * 2)))
        else:
            sentiment = "negative"
            confidence = min(1.0, 0.5 + (neg_count / (total_matches * 2)))
            
        return {
            "sentiment": sentiment,
            "confidence": round(confidence, 2)
        }

    def process(self, text: Any) -> Dict[str, Any]:
        """
        Main pipeline method: validates input, runs inference, and formats output.
        
        Args:
            text (Any): The text to process.
            
        Returns:
            Dict[str, Any]: Structured output from the agent.
        """
        self.logger.info(f"Received input for processing.")
        
        try:
            # 1. Validation
            self.validate_input(text)
            
            # 2. Inference
            result = self.inference(text)
            
            # 3. Output Formatting
            output = {
                "agent_name": self.name,
                "input_length": len(text),
                "classification": result,
                "status": "success"
            }
            
            self.logger.info(f"Processing complete. Status: {output['status']}")
            return output
            
        except AgentInputError as e:
            self.logger.error(f"Validation failed: {str(e)}")
            raise
        except Exception as e:
            self.logger.exception(f"Unexpected error during processing: {str(e)}")
            raise AgentProcessingError(f"Internal processing error: {str(e)}") from e
