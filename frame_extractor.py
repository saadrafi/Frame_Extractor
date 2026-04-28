import cv2
import os

# --- CONFIGURATION ---
VIDEO_PATH = '/Cricket_video/side_view.MOV'  # Change this to your video file
OUTPUT_DIR = 'Dataset_Frames/Front_View'   

# Create the output directory if it doesn't exist
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)
    print(f"Created directory: {OUTPUT_DIR}")

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print(f"Error: Could not open video {VIDEO_PATH}")
    exit()

total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
current_frame = 0
last_frame_drawn = -1  

print("\n--- MANUAL FRAME EXTRACTOR ---")
print("CONTROLS:")
print("  Trackbar:             Scrub quickly through the video")
print("  Right Arrow (or 'D'): Step forward one frame")
print("  Left Arrow  (or 'A'): Step backward one frame")
print("  'S':                  SAVE the current frame")
print("  'Q' or ESC:           Quit")
print("------------------------------\n")

# 1. Create the window FIRST so we can attach a trackbar to it
cv2.namedWindow("Frame Extractor")

# 2. Add the trackbar (A dummy lambda function is used because we handle logic in the loop)
cv2.createTrackbar("Scrub", "Frame Extractor", 0, total_frames - 1, lambda x: None)

# Variables to hold frame data
original_frame = None
display_frame = None

while True:
    # 3. Check if the user dragged the trackbar
    trackbar_pos = cv2.getTrackbarPos("Scrub", "Frame Extractor")
    if trackbar_pos != current_frame:
        current_frame = trackbar_pos
        
    # 4. Only read from the video file if the frame number actually changed
    if current_frame != last_frame_drawn:
        cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
        ret, original_frame = cap.read()
        
        if not ret:
            print("End of video reached.")
            break
            
        last_frame_drawn = current_frame
            
        # Resize and add text overlay
        display_frame = cv2.resize(original_frame, (1280, 720))
        text = f"Frame: {current_frame} / {total_frames}"
        cv2.putText(display_frame, text, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(display_frame, "Press 'S' to Save", (30, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    
    # Update the window continuously
    cv2.imshow("Frame Extractor", display_frame)
    
    # 5. Wait 50ms for a key press (keeps UI responsive for trackbar dragging)
    key = cv2.waitKeyEx(50)
    
    # Check for Right Arrow (65363) or 'd' (100)
    if key == 65363 or key == ord('d'):
        current_frame = min(total_frames - 1, current_frame + 1)
        cv2.setTrackbarPos("Scrub", "Frame Extractor", current_frame) 
        
    # Check for Left Arrow (65361) or 'a' (97)
    elif key == 65361 or key == ord('a'):
        current_frame = max(0, current_frame - 1)
        cv2.setTrackbarPos("Scrub", "Frame Extractor", current_frame) 
        
    # Check for 's' (115) - SAVE FRAME
    elif key == ord('s'):
        filename = os.path.join(OUTPUT_DIR, f"frame_{current_frame:05d}.jpg")
        cv2.imwrite(filename, original_frame) 
        print(f"SUCCESS: Saved {filename}")
        
        # Give visual feedback that it saved
        flash_frame = display_frame.copy()
        cv2.putText(flash_frame, "SAVED!", (30, 140), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
        cv2.imshow("Frame Extractor", flash_frame)
        cv2.waitKey(200) # Pause to show the flash
        
    # Check for 'q' (113) or ESC (27)
    elif key == ord('q') or key == 27:
        print("Exiting extractor...")
        break

cv2.destroyAllWindows()
cap.release()