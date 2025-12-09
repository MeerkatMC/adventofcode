#!/usr/bin/env python3
# --- Day 1: Secret Entrance ---
# https://adventofcode.com/2025/day/1

import argparse

def wrapping_decr( value : int, step: int, max : int ) -> int:
   return ((value + max) - step) % max

def wrapping_incr( value : int, step: int, max : int ) -> int:
   return (value + step) % max

def process_input( filename: str ) -> None:
   with open( filename ) as f:
      raw_data = f.read()

   lines = raw_data.splitlines()

   count : int = 0
   start : int = 50
   max   : int = 100
   current : int = start
   step : int = 0

   for ln in lines:
      step = int(ln[1:])

      if ln[0] == 'L':
         current = wrapping_decr(current, step, max)

      if ln[0] == 'R':
         current = wrapping_incr(current, step, max)

      if 0 == current:
         count = count + 1

   print( "Password is:", count )

if __name__ == "__main__":
   parser = argparse.ArgumentParser( description = 'Day 1a' )
   parser.add_argument( 'filename', type=str, help='Input' )
   args = parser.parse_args()

   process_input( args.filename )
