------------------------------------------Hand Finger Counter--------------------------------------------------------

This is my initial computer vision project (developed using Python, OpenCV and MediaPipe).

I was keen to try out hand tracking – and develop something which could recognise my hands (via a webcam) and count how many fingers I am showing.

This is not overly complicated, this allowed me to investigate how hand landmarks can be recognised and utilised to create interactive applications.

What it can do

Detect up to 2 hands (via a webcam).

Recognise left and right hands.

Identify 21 hand landmarks.

Measure distance from wrist to fingertips.

Recognise when 4 fingers are open or closed.

Show (in real-time) how many fingers are being shown.

How I made it

I used MediaPipe’s Hand Landmarker to recognise hands and obtain the associated hand landmarks.

For each hand, I then measured the distance between the wrist and finger tips.

I then tried various hand postures (for example open hand, closed fist and single fingers lifted). Using these measurements I established suitable thresholds to recognise when fingers were open and/or closed.

Lastly, I used OpenCV to show both the webcam image and recognised hand landmarks – along with the finger count.

Technologies

Python
OpenCV
MediaPipe
NumPy

## Finger Landmarks

Below are the landmark indexes I used to recognise fingers:

Thumb4

Index8

Middle12

Ring16

Pinky20

At present, I am just recognising 4 fingers

Thresholds

As above, I tested a range of hand postures. From this I determined suitable thresholds for recognising when fingers were open and/or closed. These are shown below:

Index8= 0.65
Middle12= 0.65
Ring16= 0.60
Pinky20= 0.55

Again, these thresholds are suitable for my current implementation. Depending on both hand and camera positions however, further tweaks may be necessary.


What I learnt

Whilst developing this project I was able to:

Use OpenCV to control a webcam.

Use MediaPipe’s Hand Landmarker.

Access and manipulate hand landmarks.

Use NumPy to calculate Euclidean distances.

Implement simple threshold recognition.

Simultaneously recognise both hands.

Next steps

Continuing to develop this project, some of the areas I would like to look at going forward include:

Implementing recognition of thumbs.

Enhancing recognition of both hands.


