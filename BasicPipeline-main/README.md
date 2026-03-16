# Setup
  1. Clone the repository
```git
  git clone https://github.com/Haru-explore/BasicPipeline.git
  cd script
```
  2. Install dependencies
```python
  pip install uv
  uv sync
```
  3. Configure Kaggle API
     
    Go to your Kaggle account settings
    Generate an API token (Legacy for now)
    Download kaggle.json

Place it in:
```path
~/.kaggle/kaggle.json
```
 user folder in windows

Set permissions:
```path
chmod 600 ~/.kaggle/kaggle.json 
```
Not needed for windows users

# Thing done Till now

Very basic extractor for kaggle API that authenticates and downloads the file
