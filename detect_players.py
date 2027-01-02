from ultralytics import YOLO

PERSON = 0
BALL = 32

model = YOLO("yolo26n.pt")
result = model("match.png", imgsz=1280, classes=[PERSON, BALL])[0]

found = [int(box.cls) for box in result.boxes]
print("People:", found.count(PERSON))
print("Balls:", found.count(BALL))

result.save("detected.png")