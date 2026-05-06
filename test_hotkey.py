from pynput import keyboard

print("Listener started. Press any key (Ctrl+C to quit)...")

def on_press(key):
    print(f"Pressed: {key}")

def on_release(key):
    print(f"Released: {key}")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()