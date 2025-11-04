import math
import sys
from tabulate import tabulate
import random
import tkinter as tk
from PIL import Image, ImageTk

def Greedy(n, current_hour, current_minute, road, speed_limit, closing):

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
        nonlocal current_hour, current_minute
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
        nonlocal minim, current_hour, current_minute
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
    return st