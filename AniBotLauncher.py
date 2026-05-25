import keyboard
import subprocess

print("="*35)
print("🤖 AniBot Launcher Ready!")
print("Press Ctrl+Shift+Z to launch AniBot v1.5")
print("="*35)

launched = False

while True:
    if keyboard.is_pressed('ctrl+shift+z') and not launched:
        launched = True
        print("\nLaunching AniBot...\n")
        subprocess.run(["python", "AniBot.py"])
        break
