# AI Automation & Agent System

This project demonstrates a production-quality, class-based AI Agent implementation in Python. It handles input validation, logging, modular execution (via a mocked sentiment engine suitable for safe local execution), and structured output formatting.

## Features

- **Class-Based Architecture**: Modular design located in `src/agent.py`.
- **Robust Error Handling**: Distinct exception mapping via custom `AgentInputError` and `AgentProcessingError`.
- **Comprehensive Logging**: Automatically logs lifecycle events, execution metrics, and faults directly to rotating `logs/agent.log`.
- **Validation Guidelines**: Strict pre-inference type and value constraints ensuring safe data processing.
- **Unit Testing Ecosystem**: Deep test coverage including standard use-cases, bounds, and large-string analysis utilizing `pytest`.
- **CLI Interface**: Robust CLI using standard `argparse`.

## Project Structure

```text
.
├── data/
│   └── sample_data.jsonl    # Sanitized sample inputs
├── logs/
│   └── agent.log            # Aggregated logging telemetry (auto-generated)
├── src/
│   ├── __init__.py          # Module exports
│   ├── agent.py             # Agent pipeline / class def
│   └── exceptions.py        # Core exception variants
├── tests/
│   ├── __init__.py
│   └── test_agent.py        # Valid/Invalid/Edge suite
├── main.py                  # CLI Driver
├── requirements.txt         # Project requirements
└── README.md                # General guidance
```

## Setup Instructions

1. **Clone configuration** (if downloaded/forked) and change working directory.
2. **Setup virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

Execute the AI agent inference loop using standard terminal commands. All operations stream immediately to stdout alongside comprehensive logs written in background to `/logs/agent.log`.

### Standard Run

```bash
python main.py --input "This project represents a great success in agentic workflows!"
```

**Output Configuration:**
```json
--- Agent Output ---
{
  "agent_name": "CLI-Agent",
  "input_length": 62,
  "classification": {
    "sentiment": "positive",
    "confidence": 1.0
  },
  "status": "success"
}
--------------------
```

### Invalid Input Diagnostics:
The agent cleanly traps and emits errors contextually:
```bash
python main.py --input "   "
```
```
[Error] Invalid Input: Input string cannot be empty.
```

## Testing Protocol

Utilize the included test suite targeting happy path extraction, failure trapping and high-throughput limits:

```bash
pytest tests/
```

To run testing with fully expanded test outputs:
```bash
pytest tests/ -v
```
