# Frame Extractor

This project provides a manual OpenCV frame extractor for cricket video analysis. It lets you scrub through a video with a trackbar or keyboard, then save selected frames into a dataset folder.

## Clone

```bash
git clone https://github.com/saadrafi/Frame_Extractor.git
cd Frame_Extractor
```

## Set Up The Environment

Create the virtual environment:

```bash
python -m venv env
```

Activate it:

### macOS / Linux

```bash
source env/bin/activate
```

### Windows Command Prompt

```cmd
env\Scripts\activate.bat
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

To stop using it, run:

```bash
deactivate
```

## Run

Make sure `frame_extractor.py` points to a valid video file in `Cricket_video/`.

```bash
python frame_extractor.py
```

## Controls

- Drag the trackbar to move through frames quickly.
- Use `A` / `D` or the left / right arrow keys to step one frame.
- Press `S` to save the current frame into `Dataset_Frames/Front_View/`.
- Press `Q` or `Esc` to quit.
