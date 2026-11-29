# Computer Vision Mini Project

# Student Details
- Name: Bharti
- Roll Number: 2402309028
- Section: A
- Course: BCA Semester V

# Project Title
Face Detection and Counting

# Aim
To detect and count human faces in an image using Python and OpenCV. The program detects frontal faces and draws green bounding boxes around them.

# Installation
Install the required library using the command:

```bash
py -m pip install opencv-python
```

# Run Instructions
1. Open the project folder in VS Code.
2. Keep the input image in the same folder as the Python file.
3. Open the terminal.
4. Run the program using:

```bash
py face_detection.py
```

5. The program displays the detected faces and prints the face count in the terminal.

# Sample Outputs

# Output 1
![Sample output 1](screenshot_1.png)

# Output 2
![Sample output 2](screenshot_2.png)

## Result
The face detection program was successfully tested on two different images. Green bounding boxes were drawn around detected faces. In the group image, the program reported some extra detections. This shows that Haar Cascade may produce incorrect counts due to face angle, lighting and image conditions.