## Project Overview
This repository focuses on extracting features from voice/audio data, likely for ML or signal processing tasks. The main script is `model_predictor.py`.

## Architecture & Data Flow
- **Single-script architecture**: All core logic currently resides in `model_predictor.py`.
- **Input/Output**: Expect audio file inputs (format and location conventions should be inferred from the script). Outputs are likely feature vectors or predictions.
- **Dependencies**: All required Python packages are listed in `requirements.txt`. Install them before running any code.

## Developer Workflows
- **Setup**: Install dependencies with `pip install -r requirements.txt`.
- **Running**: Execute `model_predictor.py` directly for main functionality. Use `python model_predictor.py [args]` (check script for argument details).
- **Testing**: No explicit test files found. If tests are present in the script, run them as part of the main script or add test scripts as needed.
- **Debugging**: Add print statements or use Python debuggers (e.g., `pdb`).

## Conventions & Patterns
- **Script-based organization**: All logic is in a single file. Modularize if codebase grows.
- **Requirements management**: Use `requirements.txt` for dependencies.
- **No custom rules or agent instructions found**: Follow standard Python best practices unless otherwise specified in future updates.

## Integration Points
- **External dependencies**: Only those listed in `requirements.txt`.
- **No explicit cross-component communication**: All logic is local to the script.

## Key Files
- `model_predictor.py`: Main logic for feature extraction and prediction.
- `requirements.txt`: Python dependencies.

## Example Workflow
```bash
# Install dependencies
pip install -r requirements.txt

# Run main script
python model_predictor.py [input_audio.wav]
```

## Recommendations for AI Agents
- Read `model_predictor.py` to understand input formats, feature extraction logic, and output structure.
- If adding new features, consider refactoring into multiple modules as the codebase grows.
- Document any new conventions or workflows in this file for future agents.
