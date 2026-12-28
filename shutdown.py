import os
from pynput import mouse, keyboard
import random
import tkinter as tk

shutdown = False
counter = 0
def roll():
    global shutdown, counter
    if random.randint(1, 100000) == 29843 and not shutdown:
        shutdown = True
        os.system("shutdown /r /t 20")
        mouse_listener.stop()
        key_listener.stop()
    else:
        counter += 1
        print(counter)


def onClick(x, y, button, pressed):
    if pressed:
        roll()

def keyPress(key):
    roll()


mouse_listener = mouse.Listener(on_click=onClick)
key_listener = keyboard.Listener(on_press=keyPress)


mouse_listener.start()
key_listener.start()


try:
    while mouse_listener.is_alive() and key_listener.is_alive():
        mouse_listener.join(timeout=0.2)
        key_listener.join(timeout=0.2)
except KeyboardInterrupt:
    pass
finally:
    mouse_listener.stop()
    key_listener.stop()



if shutdown:
    root = tk.Tk()
    root.title("RESTART")
    root.configure(bg="#000000")
    
    tk.Label(
        root,
        text= "yo your shit is about to die ",
        font=("Arial", 48),
        bg="#000000",
        fg="#FFFFFF"
        ).pack(expand=True)
    
    root.mainloop()
