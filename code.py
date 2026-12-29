import time
import winsound

timer = int(input("Timer for (seconds) : ").strip())

for i in range(timer, 0, -1):
    time.sleep(1)
    seconds = i % 60
    minutes = int(i / 60) % 60
    hours = int(i / 3600) % 12
    
    print(f"{hours:02}:{minutes:02}:{seconds:02}")

print("Time's Up")

# Double-chirp burst repeated 4 times
for _ in range(4):
    winsound.Beep(1000, 140)
    time.sleep(0.08)
    winsound.Beep(1500, 180)
    time.sleep(0.25)

# Escalating final chime
for freq, dur in [(800, 150), (1000, 150), (1250, 150), (1600, 400)]:
    winsound.Beep(freq, dur)
    time.sleep(0.06)