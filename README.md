# Webcam Capture — Python desktop app (Tkinter + OpenCV)

This small project is a simple desktop app that opens a GUI with two buttons (YES / NO). Clicking YES captures a photo from your webcam and saves it to `webcam_app/captured_images`.

Contents
- `webcam_app/gui.py` — Tkinter UI
- `webcam_app/camera.py` — capture helper (warm-up frames + basic low-light correction)
- `webcam_app/storage.py` — saves images to disk
- `main.py` — small launcher that runs the package

Quick start
1. Open Terminal and change to the project directory:

```bash
cd "/Users/macbook/Documents/Intership/camara accs "
```

2. Create and activate a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m webcam_app.main
```

Or run the convenience launcher:

```bash
python main.py
```

Testing

Run the unit tests (pytest):

```bash
pip install pytest
python -m pytest -q
```

Troubleshooting: dark or out-of-focus photos
- Lighting: the most effective fix is to add more light. Webcams rely on sufficient illumination for exposure and focus.
- Lens: clean the camera lens and ensure it's not obstructed.
- Warmup: the app already discards a few initial frames so the camera can adjust exposure; run the app and wait a moment before clicking YES if needed.
- Process identity: on macOS, permissions and camera behavior are tied to the calling executable. Run consistently from the same interpreter (e.g., your venv) or package the app into a macOS bundle to improve consistent behavior.
- Auto-adjust: the app will apply a simple brightness correction automatically when the captured frame is very dark; this helps in low light but doesn't replace proper lighting.
- Focus: most built-in webcams have limited programmable focus controls. If images are consistently out of focus:
  - try moving closer to the camera,
  - try a different camera (external USB webcam usually performs better), or
  - check camera settings in other camera apps to confirm autofocus works there.

Advanced fixes (I can implement any of these if you want):
- Increase capture resolution and allow the camera more warmup frames for better exposure.
- Add a short preview window after capture so you can accept/retake photos.
- Attempt to set camera properties such as `CAP_PROP_FRAME_WIDTH`, `CAP_PROP_FRAME_HEIGHT`, `CAP_PROP_EXPOSURE` and `CAP_PROP_AUTOFOCUS` (best-effort — support varies by platform and camera driver).
- Package the app as a macOS `.app` and code-sign it so macOS remembers camera permission permanently.

If you'd like, tell me which improvement you want next (e.g., increase resolution, add preview/retake, expose an optional delay, or create a macOS app bundle) and I will implement it.
# Webcam Capture — Python desktop app (Tkinter + OpenCV)

This small project shows an example Python desktop application using Tkinter for the UI and OpenCV for webcam access.

What it does
- Opens a small window with two buttons: YES and NO
- When `YES` is clicked the app captures an image from the webcam and saves it into `webcam_app/captured_images`
	- When `YES` is clicked the app captures an image from the webcam and saves it into `webcam_app/captured_images`
- When `NO` is clicked the app asks whether you want to close the application

Run locally

1. Create a virtual environment and install requirements

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Start the application from repository root

```bash
python -m webcam_app.main
```

Notes
- Tkinter is included in most Python installations but on some platforms (Linux/macOS) you may need an additional package to enable it.
- If there is no webcam the app will show an error popup instead of saving an image.

Testing

Run the unit tests (uses pytest):

```bash
pip install pytest
pytest -q
```
