import math
import sys
from tabulate import tabulate
import random
import tkinter as tk
from PIL import Image, ImageTk
from BnBFunction import BranchBound
from GreedyFunction import Greedy
from BkFunction import Backtrack

n = int(input("Enter the number of coordinates to capture: "))
current_time = str(input("Enter the current time at the start of the travel: "))
current_hour, current_minute = current_time.split(':')
current_hour = int(current_hour)
current_minute = int(current_minute)

root = tk.Tk()
root.title("Draw Lines Between Selected Points")

root.geometry("1600x850")

image_path = "images/USMap(3).png"  
image = Image.open(image_path)
photo = ImageTk.PhotoImage(image)

canvas = tk.Canvas(root, width=photo.width(), height=photo.height())
canvas.pack()
canvas.create_image(0, 0, anchor=tk.NW, image=photo)

coordinates = []
#coordinates = [(81, 23), (208, 38), (90, 132), (134, 215), (221, 138), (354, 75), (283, 122), (327, 214)]
#coordinates = [(79, 64), (146, 195), (199, 53), (307, 63), (325, 236)]

points_counter = 0

def on_click(event):
    global points_counter
    if points_counter < n:
        coordinates.append((event.x, event.y))
        canvas.create_text(event.x, event.y, text=str(points_counter), font=("Arial", 24), fill="black")
        points_counter += 1
    if points_counter == n:
        root.quit()

if not coordinates:
    canvas.bind("<Button-1>", on_click)
    root.mainloop()
else:
    while points_counter < n:
        canvas.create_text(coordinates[points_counter][0], coordinates[points_counter][1], text=str(points_counter), font=("Arial", 18), fill="black")
        points_counter += 1

matrix = [[1 for _ in range(n)] for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i == j:
            matrix[i][j] = 0

print("Matrix of adjacency: ")
print(tabulate(matrix, tablefmt="fancy_grid"))

print("Matrix of distances: ")
road = matrix
for i in range(n):
    for j in range(i + 1, n):
        if matrix[i][j] == 1:
            distance = int(math.sqrt((coordinates[j][0] - coordinates[i][0]) ** 2 +
                                     (coordinates[j][1] - coordinates[i][1]) ** 2))
            road[i][j] = road[j][i] = distance

print(tabulate(road, tablefmt="fancy_grid"))

speed_limit = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n - 1):
    for j in range(i + 1, n):
        value = random.choice(range(30, 180, 5))
        speed_limit[i][j] = speed_limit[j][i] = value

print("Matrix of speed limits on roads: ")
print(tabulate(speed_limit, tablefmt="fancy_grid"))

closing = [('06:00', '10:00'), ('09:00', '11:00'), ('13:00', '15:00'), ('14:00', '16:00'), ('10:00', '12:00'), ('17:00', '19:00'), ('11:00', '13:00'), ('15:00', '16:00')]
headers = ["Start Time", "End Time"]
print(tabulate(closing, headers=headers, tablefmt="fancy_grid"))

finalG = Greedy(n, current_hour, current_minute, road, speed_limit, closing)
finalBB = BranchBound(n, current_hour, current_minute, road, speed_limit, closing)
finalBk = Backtrack(n, current_hour, current_minute, road, speed_limit, closing)

final = []
lines_drawn = []
line_counter = 0

def on_key_press(event):
    global line_counter, final
    if event.char == 'n' and line_counter < n:
        x1, y1 = coordinates[final[line_counter]]
        x2, y2 = coordinates[final[line_counter + 1]]
        line = canvas.create_line(x1, y1, x2, y2, fill="red", width=2, arrow = tk.LAST, arrowshape=(16, 20, 6))
        lines_drawn.append(line)
        line_counter += 1

def delete_all_lines():
    global lines_drawn
    for line in lines_drawn:
        canvas.delete(line)
    lines_drawn = []

def drawing_BranchBound():
    global final, line_counter
    delete_all_lines()
    final = finalBB
    line_counter = 0
    root.bind("<Key>", on_key_press)

def drawing_Greedy():
    delete_all_lines()
    global final, line_counter
    final = finalG
    line_counter = 0
    root.bind("<Key>", on_key_press)

def drawing_Backtracking():
    delete_all_lines()
    global final, line_counter
    final = finalBk
    line_counter = 0
    root.bind("<Key>", on_key_press)

button_branchbound = tk.Button(root, 
                        text="Branch&Bound", 
                        command=drawing_BranchBound,
                        bg = "lightblue",
                        fg="black",         
                        font=("Helvetica", 14, "bold"),  
                        borderwidth=5,      
                        relief="raised",    
                        padx=10,            
                        pady=5,
                        activebackground="lightgreen",   
                        activeforeground="black")
button_branchbound.pack(side = tk.LEFT, padx = (520, 10) )

button_greedy = tk.Button(root, 
                        text="Greedy", 
                        command=drawing_Greedy,
                        bg = "lightblue",
                        fg="black",         
                        font=("Helvetica", 14, "bold"),  
                        borderwidth=5,      
                        relief="raised",    
                        padx=10,            
                        pady=5,
                        activebackground="lightgreen",   
                        activeforeground="black") 
button_greedy.pack(side = tk.LEFT, padx = 50)

button_backtracking = tk.Button(root, 
                        text="Backtracking", 
                        command=drawing_Backtracking,
                        bg = "lightblue",
                        fg="black",         
                        font=("Helvetica", 14, "bold"),  
                        borderwidth=5,      
                        relief="raised",    
                        padx=10,            
                        pady=5,
                        activebackground="lightgreen",   
                        activeforeground="black")         
button_backtracking.pack(side = tk.LEFT, padx = 10)

root.mainloop()