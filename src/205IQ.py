#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## B-MAT-400-PAR-4-1-205IQ-ashwin.sagodira [WSL: Ubuntu-18.04]
## File description:
## 205IQ
##
import math
import sys

def error(argv):
    if (len(argv) != 3):
        print("Wrong number of arguments")
        return False
    for i in range (1, len(argv)):
        if argv[i].isdigit() == 0:
            print("Wrong arguments")
            return False
        if int(argv[i]) < 0 or int(argv[i]) > 200:
            print("Arguments have to be between 0 and 200")
            return False
    return True


def main(argv):
    if error(argv) == False:
        exit(84)


if (__name__ == "__main__"):
    main(sys.argv)