import tkinter as tk
from tkinter import colorchooser, filedialog
from PIL import Image, ImageDraw

# Create the main window
root = tk.Tk()
root.title("Advanced Paint App")
root.geometry("900x650")
root.configure(bg="#e0f7fa")

# Canvas size
CANVAS_WIDTH = 800
CANVAS_HEIGHT = 500

# Default settings
pen_color = "black"
brush_size = 5
eraser_mode = False

# Create a blank image for saving
image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "white")
draw_image = ImageDraw.Draw(image)

# Canvas
canvas = tk.Canvas(root, bg="white", width=CANVAS_WIDTH, height=CANVAS_HEIGHT)
canvas.pack(pady=10)

# Drawing function
def draw(event):
    global pen_color
    x1, y1 = (event.x - brush_size), (event.y - brush_size)
    x2, y2 = (event.x + brush_size), (event.y + brush_size)
    color = "white" if eraser_mode else pen_color
    canvas.create_oval(x1, y1, x2, y2, fill=color, outline=color)
    draw_image.ellipse([x1, y1, x2, y2], fill=color, outline=color)

# Color chooser
def choose_color():
    global pen_color, eraser_mode
    color = colorchooser.askcolor(title="Pick a color")
    if color[1]:
        pen_color = color[1]
        eraser_mode = False

# Clear canvas
def clear_canvas():
    global image, draw_image
    canvas.delete("all")
    image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "white")
    draw_image = ImageDraw.Draw(image)

# Eraser tool
def use_eraser():
    global eraser_mode
    eraser_mode = True

# Save image
def save_image():
    file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                             filetypes=[("PNG Files", "*.png")])
    if file_path:
        image.save(file_path)
        print(f"Image saved as {file_path}")

# Brush size control
def change_brush_size(val):
    global brush_size
    brush_size = int(val)

# --- Control Panel ---
control_frame = tk.Frame(root, bg="#e0f7fa")
control_frame.pack()

tk.Button(control_frame, text="Color", command=choose_color, bg="#4caf50", fg="white", font=("Arial", 12)).grid(row=0, column=0, padx=5)
tk.Button(control_frame, text="Eraser", command=use_eraser, bg="#fbc02d", fg="black", font=("Arial", 12)).grid(row=0, column=1, padx=5)
tk.Button(control_frame, text="Clear", command=clear_canvas, bg="#f44336", fg="white", font=("Arial", 12)).grid(row=0, column=2, padx=5)
tk.Button(control_frame, text="Save", command=save_image, bg="#2196f3", fg="white", font=("Arial", 12)).grid(row=0, column=3, padx=5)

tk.Label(control_frame, text="Brush Size:", font=("Arial", 12), bg="#e0f7fa").grid(row=0, column=4, padx=(20,5))
tk.Scale(control_frame, from_=1, to=20, orient=tk.HORIZONTAL, command=change_brush_size, bg="#e0f7fa").grid(row=0, column=5)

# Bind draw function
canvas.bind("<B1-Motion>", draw)

# Run the app
root.mainloop()
