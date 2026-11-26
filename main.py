import subprocess
import sys

print("=" * 60)
print("🇮🇳 DAILY INDIAN NEWS AGENT STARTED")
print("=" * 60)

steps = [
    "news_fetcher.py",
    "image_downloader.py",
    "script_writer.py",
    "text_to_speech.py",
    "thumbnail_generator.py",
    "video_generator.py",
    "youtube_upload.py"
]

for step in steps:
    print(f"\n{'=' * 60}")
    print(f"Running {step}...")
    print("=" * 60)

    try:
        subprocess.run(
            [sys.executable, step],
            check=True
        )
        print(f"✅ {step} completed successfully.")

    except subprocess.CalledProcessError as e:
        print(f"❌ Error while running {step}")
        print(e)
        sys.exit(1)

print("\n🎉 DAILY INDIAN NEWS VIDEO CREATED AND UPLOADED SUCCESSFULLY!")