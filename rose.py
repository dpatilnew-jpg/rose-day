import tkinter as tk
from PIL import Image, ImageTk

# ---------- PAGE 2 ----------
def open_page2():
    page2 = tk.Toplevel(root)
    page2.title("For You 🌹")
    page2.geometry("800x600")
    page2.resizable(False, False)

    bg2_image = Image.open(r"C:\Users\Disha Patil\Downloads\rose1.jpg")
    bg2_image = bg2_image.resize((800, 600))
    bg2_photo = ImageTk.PhotoImage(bg2_image)

    canvas2 = tk.Canvas(page2, width=800, height=600)
    canvas2.pack(fill="both", expand=True)

    canvas2.bg2 = bg2_photo  # keep reference
    canvas2.create_image(0, 0, image=bg2_photo, anchor="nw")

    canvas2.create_text(
        400, 450,
        text="Accept this beautiful flower 😉🌹️",
        fill="black",
        font=("Times New Roman", 32, "bold")
    )

    


# ---------- PAGE 1 (UNCHANGED) ----------
root = tk.Tk()
root.title("Rose Day 🌹")
root.geometry("800x600")
root.resizable(False, False)

bg_image = Image.open(r"C:\Users\Disha Patil\Downloads\roses.jpg")
bg_image = bg_image.resize((800, 600))
bg_photo = ImageTk.PhotoImage(bg_image)

canvas = tk.Canvas(root, width=800, height=600)
canvas.pack(fill="both", expand=True)

canvas.bg_photo = bg_photo
canvas.create_image(0, 0, image=bg_photo, anchor="nw")

canvas.create_text(
    400, 230,
    text="🌹 Happy Rose Day MyB🌹",
    fill="white",
   font=("Georgia", 36, "bold")
)


# 👉 ONLY NEW THING: Next button
next_button = tk.Button(
    root,
    text="Next ⬇️",
    font=("Arial", 14, "bold"),
    bg="#8b0000",
    fg="white",
    command=open_page2
)

canvas.create_window(400, 520, window=next_button)

root.mainloop()
