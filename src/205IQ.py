#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-205IQ-ashwin.sagodira [WSL: Ubuntu-18.04]
## File description:
## 205IQ
##
import math as m
import sys

tab = []    

def error(argv):
    if (len(argv) < 3 or len(argv) > 5):
        print("Wrong number of arguments")
        return False
    for i in range (1, len(argv)):
        if argv[i].isdigit() == 0:
            print("Wrong arguments")
            return False
        if int(argv[i]) < 0 or int(argv[i]) > 200:
            print("Arguments have to be between 0 and 200")
            return False
    if (len(argv) == 5 and argv[4] < argv[3]):
        return False
    return True

def normal_dist(x, y):
    i = 0
    res = 0
    while (i != 200):
        res = (1 / (y * m.sqrt(2 * m.pi))) * m.exp(-1 * (pow(i - x, 2)) / (2* pow(y,2)))
        tab.append(res)
        i += 1

def normal_dist_single(x, ite, y):
    return (1 / (y * m.sqrt(2 * m.pi))) * m.exp(-1 * (pow(ite - x, 2)) / (2* pow(y,2)))

def find_percentage(x, y, min, max):
    i = min * 100
    res = 0.0
    while (i != max * 100):
        res += normal_dist_single(x, i / 100, y) ##(1 / (y * m.sqrt(2 * m.pi))) * m.exp(-1 * (pow(i - x, 2)) / (2* pow(y,2)))
        i += 1
    return res

def main(argv):
    if error(argv) == False:
        exit(84)

    if (len(argv) == 3):
        normal_dist(int(argv[1]), int(argv[2]))
        for i in range (0, 200):
            print(i, "%.5f" % tab[i])
    
    if (len(argv) == 4):
        res = find_percentage(int(argv[1]), int(argv[2]), 0, int(argv[3]))
        print(str(round(res, 1)) + "% of people have an IQ inferior to " + str(argv[3]))

    if (len(argv) == 5):
        res = find_percentage(int(argv[1]), int(argv[2]), int(argv[3]), int(argv[4]))
        print(str(round(res, 1)) + "% of people have an IQ between " + str(argv[3]) + " and " + str(argv[4]))


if (__name__ == "__main__"):
    main(sys.argv)