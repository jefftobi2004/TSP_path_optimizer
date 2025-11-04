import math
import sys
from tabulate import tabulate
import random
import tkinter as tk
from PIL import Image, ImageTk

def Backtrack(n, current_hour, current_minute, road, speed_limit, closing):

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
        nonlocal solutie, current_hour, current_minute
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
        nonlocal solutie, sum, time_spent, final, distance, minim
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
            #afisare(st, k, sum, round(time_spent,2), 0)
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
    return final