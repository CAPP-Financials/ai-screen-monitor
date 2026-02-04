# bash

# 1. Create project directory
mkdir claude-screen-monitor
cd claude-screen-monitor

# 2. Save all files (screen_monitor.py, config.py, utils.py, requirements.txt)

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install Tesseract (macOS example)
brew install tesseract

# 5. Set your API key
export ANTHROPIC_API_KEY='sk-ant-...'

# 6. Run!
python screen_monitor.py