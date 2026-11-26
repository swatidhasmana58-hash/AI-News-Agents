import asyncio
import edge_tts
import os

OUTPUT_FILE = "audio/news_voice.mp3"

async def generate_voice(text):
    os.makedirs("audio", exist_ok=True)

    communicate = edge_tts.Communicate(
        text=text,
        voice="en-US-JennyNeural"
    )

    await communicate.save(OUTPUT_FILE)

    print(f"Voice saved as: {OUTPUT_FILE}")


if __name__ == "__main__":

    with open("news_script.txt", "r", encoding="utf-8") as f:
        news_script = f.read()

    asyncio.run(generate_voice(news_script))