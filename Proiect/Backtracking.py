import math
import sys
from tabulate import tabulate
import random

n = int(input("Enter the number of coordinates to capture: "))
current_time = str(input("Enter the current time at the start of the travel: "))
current_hour, current_minute = current_time.split(':')
current_hour = int(current_hour)
current_minute = int(current_minute)

coordinates = [(81, 23), (208, 38), (90, 132), (134, 215), (221, 138), (354, 75), (283, 122), (327, 214)]
#coordinates = [(79, 64), (146, 195), (199, 53), (307, 63), (325, 236)]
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

viz = [0] * n
st = [0] * (n + 1)

def time_necessary(distance, speed):
    time = round(distance / speed, 2)
    return time

def verificare(val, poz):
    if val != 0 and viz[poz] != 1:
        return 1
    return 0

def afisare(st, k, total_distance, total_time, end):
    nr = 0
    global solutie, current_hour, current_minute
    solutie += 1
    if end == 1:
        solutie = "Finala"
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

def bk(k):
    global solutie, sum, time_spent, final, distance, minim
    if k < n:
        for i in range(n):
            if verificare(road[st[k - 1]][i], i):
                time = time_necessary(road[st[k - 1]][i], speed_limit[st[k - 1]][i])
                if validare(time, i):
                    sum += road[st[k - 1]][i]
                    time_spent += time
                    st[k] = i
                    viz[i] = 1
                    bk(k + 1)
                    viz[i] = 0
                    sum -= road[st[k - 1]][i]
                    time_spent -= time
    else:
        if road[st[k - 1]][0] != 0:
            st[k] = 0
        afisare(st, k, sum, round(time_spent,2), 0)
        if minim > time_spent:
            for i in range (k):
                final[i] = st[i]
            minim = time_spent
            distance = sum
distance = 0
minim = sys.maxsize
final = [0] * (n + 1)
st[0] = 0
viz[0] = 1
solutie = 0
sum = 0
time_spent = 0
bk(1)
afisare(final, n, distance, round(minim,2), 1)