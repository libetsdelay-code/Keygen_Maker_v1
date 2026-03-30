#!/usr/bin/env python3

import sys 

def generate_key(name,name_binary): #2 argm 
    key = 0 #iniate the genkey at 0 
    # (sum_fction ^ name[0]*3) operand to do 
    for c in name:
        key += ord(c)  # sum of every char in the name 
    key ^= (ord(name[0])*3) # do the bitewise operand along with the mult of first char in the 
    key = key << ((len(name_binary)+2)&0x1f)
    return key


if __name__ == "__main__":
    print(generate_key(sys.argv[1],sys.argv[2]))
