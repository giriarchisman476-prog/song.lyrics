import time
import sys

def type_effect(text, speed=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

# Replace the text below with Ehsaas song lyrics
lyrics = [
    ("[Tuje pake jawab mila hai asal 1]", 2.5),
    ("[Tu hai wo sawal khuda ka2]", 3),
    ("[Tu mila hai a meri dua ka asal 3]", 3),
    ("[Tu muj se dur na jana 4]", 3),
]

print("🎵 Now Playing: Ehsaas 🎵\n")
time.sleep(2)

for line, delay in lyrics:
    type_effect(line)
    time.sleep(delay)

print("\n🎶 End of song 🎶")
