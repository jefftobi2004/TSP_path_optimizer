import tkinter as tk
from PIL import Image, ImageTk

n = int(input("Read the value of n: "))

# Initialize a list to store coordinates and a counter
coordinates = []
count = 0

# Function to handle click events
def on_click(event):
    global count
    if count < n:
        x, y = event.x, event.y
        coordinates.append((x, y))
        count += 1
        print(f"Clicked at: ({x}, {y})")
        if count == n:
            print("Captured all coordinates.")
            root.quit()  # Stop the Tkinter main loop

# Create the main window
root = tk.Tk()
root.title("Clickable Background Image")

# Load the background image
image_path = "images/USMap.png"  
image = Image.open(image_path)
photo = ImageTk.PhotoImage(image)

# Create a canvas and add the image to it
canvas = tk.Canvas(root, width=photo.width(), height=photo.height())
canvas.pack()

# Add the image to the canvas
canvas.create_image(0, 0, anchor=tk.NW, image=photo)

# Bind the click event to the canvas
canvas.bind("<Button-1>", on_click)

# Run the application
root.mainloop()

# Print the final list of coordinates after the GUI window is closed
print("Final coordinates:", coordinates)

