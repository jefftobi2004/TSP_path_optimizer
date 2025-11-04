import math
import sys
from tabulate import tabulate
import random
import tkinter as tk
from PIL import Image, ImageTk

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

#coordinates = []
coordinates = [(81, 23), (208, 38), (90, 132), (134, 215), (221, 138), (354, 75), (283, 122), (327, 214)]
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

'''
def generate_random_time():
    hour = random.randint(0, 23)
    minute = random.randint(0, 59)
    return f"{hour:02d}:{minute:02d}"

def random_time_interval():
    try:
        start_hour = random.randint(0, 23)
        end_hour = random.randint(0, 23)
        while start_hour >= end_hour:
            end_hour = random.randint(0, 23)
        start_minute = random.choice(range(0, 60, 5))
        end_minute = random.choice(range(0, 60, 5))
        start_time = f"{start_hour:02d}:{start_minute:02d}"
        end_time = f"{end_hour:02d}:{end_minute:02d}"
        return (start_time, end_time)
    except Exception as e:
        print(f"Error generating random time interval: {e}")
        return ("00:00", "00:00")

print("List of closing roads: ")

closing = [random_time_interval() for _ in range(n)]

headers = ["Start Time", "End Time"]
print(tabulate(closing, headers=headers, tablefmt="fancy_grid"))
'''

closing = [('06:00', '10:00'), ('09:00', '11:00'), ('13:00', '15:00'), ('14:00', '16:00'), ('10:00', '12:00'), ('17:00', '19:00'), ('11:00', '13:00'), ('15:00', '16:00')]
headers = ["Start Time", "End Time"]
print(tabulate(closing, headers=headers, tablefmt="fancy_grid"))

min_ruta = sys.maxsize
viz = [0] * n
st = [0] * (n + 1)

def time_necessary(distance, speed):
    if speed == 0:
        return 0
    time = round(distance / speed, 2)
    return time

def ruta_curenta(k):
    suma_timp = 0
    for i in range(k):
        suma_timp += time_necessary(road[st[i]][st[i + 1]], speed_limit[st[i]][st[i + 1]])
    return suma_timp

def verificare(val, k, poz):
    global min_ruta
    if val != 0 and ruta_curenta(k) < min_ruta and viz[poz] != 1:
        return 1
    return 0

def check_time(ah, am, csh, csm, ceh, cem):
    if(ah > csh and ah < ceh):
        return 0
    if(ah == csh and am > csm):
        return 0
    if(ah == ceh and am < cem):
        return 0
    return 1

def time_addition(time):
    fractional_part = time - int(time)
    arrival_hour = current_hour + int(time)
    arrival_minute = round(current_minute + fractional_part * 60)
    if arrival_minute > 59:
        arrival_hour += 1
        arrival_minute = arrival_minute - 60
    if arrival_hour > 23:
        arrival_hour = arrival_hour - 24
    return (arrival_hour, arrival_minute)

def validare(time, poz):
    arrival_hour, arrival_minute = time_addition(time)
    closing_start_hour, closing_start_minute = map(int, closing[poz][0].split(':'))
    closing_end_hour, closing_end_minute = map(int, closing[poz][1].split(':'))

    if (check_time(arrival_hour, arrival_minute, 
                   closing_start_hour, closing_start_minute, 
                   closing_end_hour, closing_end_minute)) == 1:
        return 1
    return 0

def afisare(k, total_distance, total_time):
    global solutie, current_hour, current_minute
    nr = 0
    solutie += 1
    print(f"\nSolutia {solutie}:")
    for i in range(k):
        print(st[i], "-> ", end="")
    print(st[k])
    print(f"Total distance: {total_distance} km")
    fractional_part = total_time - int(total_time)
    total_time_hours = int(total_time)
    total_time_minutes = round(fractional_part * 60)
    print(f"Total time: {total_time_hours} hours and {total_time_minutes} minutes")
    arrival_hour = current_hour + total_time_hours
    arrival_minute = current_minute + total_time_minutes
    if arrival_minute > 59:
        arrival_hour += 1
        arrival_minute = arrival_minute - 60
    if arrival_hour > 23:
        arrival_hour = arrival_hour - 24
        nr = 1
    if nr == 1:
        print(f"Time of arrival: {arrival_hour:02d}:{arrival_minute:02d} the following day")
    else:
        print(f"Time of arrival: {arrival_hour:02d}:{arrival_minute:02d} the same day")

def branch(k):
    global min_ruta, distance
    if k < n:
        for i in range(n):
            if verificare(road[st[k - 1]][i], k, i):
                if validare(ruta_curenta(k), i):
                    distance += road[st[k - 1]][i]
                    st[k] = i
                    viz[i] = 1
                    branch(k + 1)
                    viz[i] = 0
                    distance -= road[st[k - 1]][i]
    else:
        if road[st[k]][0] != 0:
            st[k + 1] = 0
        if(ruta_curenta(k) < min_ruta):
            min_ruta = ruta_curenta(k)
            afisare(k, distance, ruta_curenta(k))
            for i in range(k + 1):
                final[i] = st[i]

solutie = 0
distance = 0
final = [0] * (n + 1)
st[0] = 0
viz[0] = 1
branch(1)

line_counter = 0
def on_key_press(event):
    global line_counter
    if event.char == 'n' and line_counter < n:
        x1, y1 = coordinates[final[line_counter]]
        x2, y2 = coordinates[final[line_counter + 1]]
        canvas.create_line(x1, y1, x2, y2, fill="red", width=2, arrow = tk.LAST, arrowshape=(16, 20, 6))
        line_counter += 1

def enable_drawing():
    root.bind("<Key>", on_key_press)

draw_button = tk.Button(root, 
                        text="Enable Line Drawing", 
                        command=enable_drawing,
                        bg = "lightblue",
                        fg="black",         
                        font=("Helvetica", 14, "bold"),  
                        borderwidth=5,      
                        relief="raised",    
                        padx=10,            
                        pady=5)         
draw_button.pack()
root.mainloop()