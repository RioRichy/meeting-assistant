# AI Meeting Assistant
Audio → Whisper speech-to-text → LLM → structured summary, decisions, action items (JSON).

## Run
Install ffmpeg first (`brew install ffmpeg` / `sudo apt install ffmpeg`).
```
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key
python assistant.py meeting.mp3
```
Timing for transcription and summarization is printed – use it as your resume metric.
