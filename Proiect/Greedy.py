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

root.geometry("1600x400")

image_path = "images/USMap.png"  
image = Image.open(image_path)
photo = ImageTk.PhotoImage(image)

canvas = tk.Canvas(root, width=photo.width(), height=photo.height())
canvas.pack()
canvas.create_image(0, 0, anchor=tk.NW, image=photo)

coordinates = [(81, 23), (208, 38), (90, 132), (134, 215), (221, 138), (354, 75), (283, 122), (327, 214)]
#coordinates = [(79, 64), (146, 195), (199, 53), (307, 63), (325, 236)]
matrix = [[1 for _ in range(n)] for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i == j:
            matrix[i][j] = 0

points_counter = 0

while points_counter < n:
        canvas.create_text(coordinates[points_counter][0], coordinates[points_counter][1], text=str(points_counter), font=("Arial", 18), fill="black")
        points_counter += 1

print("Matrix of adjancecy: ")
print(tabulate(matrix, tablefmt = "fancy_grid"))

print("Matrix of distances: ")
road = matrix
for i in range(n):
    for j in range(i+1, n):
        if matrix[i][j] == 1:
            distance = int(math.sqrt((coordinates[j][0] - coordinates[i][0]) ** 2 + \
                                 (coordinates[j][1] - coordinates[i][1]) ** 2))
            road[i][j] = road[j][i] = distance

print(tabulate(road, tablefmt = "fancy_grid"))

'''
speed_limit = [[0 for _ in range(n)] for _ in range(n)]
#print("Please insert the matrix of speed limits between roads: ")
for i in range(n - 1):
    for j in range(i+1, n):
        value = random.choice(range(30, 180, 5))
        speed_limit[i][j] = speed_limit[j][i] = value
        #print(f"Speed limit between points {i} - {j}: {value}")

print("Matrix of speed limits on roads: ")
print(tabulate(speed_limit, tablefmt = "fancy_grid"))

def generate_random_time():
    hour = random.randint(0, 23)
    minute = random.randint(0, 59)
    return f"{hour:02d}:{minute:02d}"

def random_time_interval():
    start_hour = random.randint(0, 23)
    end_hour = random.randint(0, 23)
    while start_hour >= end_hour:
        end_hour = random.randint(0, 23)
    start_minute = random.choice(range(0, 60, 5))
    end_minute = random.choice(range(0, 60, 5))
    start_time = f"{start_hour:02d}:{start_minute:02d}"
    end_time = f"{end_hour:02d}:{end_minute:02d}"
    return (start_time, end_time)
'''

speed_limit = [
    [0, 97, 81, 113, 89, 105, 64, 121],
    [97, 0, 105, 121, 81, 97, 89, 113],
    [81, 105, 0, 72, 97, 89, 81, 105],
    [113, 121, 72, 0, 97, 64, 72, 81],
    [89, 81, 97, 97, 0, 113, 81, 97],
    [105, 97, 89, 64, 113, 0, 89, 97],
    [64, 89, 81, 72, 81, 89, 0, 113],
    [121, 113, 105, 81, 97, 97, 113, 0]
]

print("Speed limits between roads:")
print(tabulate(speed_limit, tablefmt = "fancy_grid"))

print("List of closing roads: ")

#closing = [random_time_interval() for _ in range(n)]
closing = [('06:00', '10:00'), ('09:00', '11:00'), ('13:00', '15:00'), ('14:00', '16:00'), ('10:00', '12:00'), ('17:00', '19:00'), ('11:00', '13:00'), ('15:00', '16:00')]

headers = ["Start Time", "End Time"]
print(tabulate(closing, headers=headers, tablefmt="fancy_grid"))

time = [[1 for _ in range(n)] for _ in range(n)]
for i in range(n):
    for j in range(n):
        if speed_limit[i][j] != 0:
            time[i][j] = round(road[i][j]/speed_limit[i][j], 2)
        else:
            time[i][j] = 0

print("Time necessary table: ")
print(tabulate(time, tablefmt = 'fancy_grid'))

viz = [0] * n
st = [0] * (n + 1)
minim = sys.maxsize

def time_necessary(distance, speed):
    time = round(distance / speed, 2)
    return time

def check_time(ah, am, csh, csm, ceh, cem):
    if(ah > csh and ah < ceh):
        return 0
    if(ah == csh and am > csm):
        return 0
    if(ah == ceh and am < cem):
        return 0
    return 1

def verificare(distance, speed, minim, poz):
    if speed == 0:
        return 0
    time = round(time_necessary(distance, speed), 2)
    if time != 0 and time < minim and viz[poz] != 1:
        return 1
    return 0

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

def validare(distance, speed, poz):
    global current_hour, current_minute
    time = round(time_necessary(distance, speed), 2)
    arrival_hour, arrival_minute = time_addition(time) 
    closing_start_hour, closing_start_minute = map(int, closing[poz][0].split(':'))
    closing_end_hour, closing_end_minute = map(int, closing[poz][1].split(':'))

    if (check_time(arrival_hour, arrival_minute, 
                   closing_start_hour, closing_start_minute, 
                   closing_end_hour, closing_end_minute)) == 1:
        return 1
    return 0

def afisare(k):
    print("Solutia prin metoda Greedy este: \n")
    for i in range(k):
        print(f"{st[i]} -> ", end = "")
    print(st[k])

def greedy(k):
    global minim, current_hour, current_minute
    st[k] = 0
    viz[k] = 1
    while k < n:
        for i in range(n):
            if verificare(road[st[k]][i], speed_limit[st[k]][i], minim, i) == 1:
                if validare(road[st[k]][i], speed_limit[st[k]][i], i) == 1:
                    minim = round(road[st[k]][i] / speed_limit[st[k]][i], 2)
                    poz = i
        if k + 1 != n:
            hour, minute = time_addition(minim)
        current_hour = hour
        current_minute = minute
        k += 1
        st[k] = poz
        viz[poz] = 1
        minim = sys.maxsize
    st[k] = 0
    current_hour, current_minute = time_addition(round(road[st[k - 1]][0] / speed_limit[st[k - 1]][0], 2))
    afisare(k)

print(current_hour, current_minute)
greedy(0)
print(f"{current_hour}:{current_minute}")

line_counter = 0
def on_key_press(event):
    global line_counter
    if event.char == 'n' and line_counter < n:
        x1, y1 = coordinates[st[line_counter]]
        x2, y2 = coordinates[st[line_counter + 1]]
        canvas.create_line(x1, y1, x2, y2, fill="red", width=2)
        line_counter += 1

root.bind("<Key>", on_key_press)
root.mainloop()
