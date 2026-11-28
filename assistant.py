import sys, os, json, time
import whisper, anthropic

PROMPT = """You are a meeting assistant. From the transcript, return ONLY valid JSON:
{"summary": "3-5 sentence summary",
 "decisions": ["..."],
 "action_items": [{"task": "...", "owner": "name or Unassigned", "deadline": "date or None"}]}

Transcript:
"""

def main(audio_path):
    t0 = time.time()
    model = whisper.load_model("base")
    transcript = model.transcribe(audio_path)["text"]
    t1 = time.time()

    client = anthropic.Anthropic()
    msg = client.messages.create(
        model=os.getenv("MODEL", "claude-sonnet-5-5"), max_tokens=1500,
        messages=[{"role": "user", "content": PROMPT + transcript}])
    raw = msg.content[0].text.strip().removeprefix("```json").removesuffix("```").strip()
    result = json.loads(raw)

    result["transcript"] = transcript
    result["timing_sec"] = {"transcription": round(t1 - t0, 1), "summarization": round(time.time() - t1, 1)}
    with open("meeting_output.json", "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps({k: v for k, v in result.items() if k != "transcript"}, indent=2))

if __name__ == "__main__":
    main(sys.argv[1])
