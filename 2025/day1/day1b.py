#!/usr/bin/env python3
# --- Day 1: Secret Entrance ---
# https://adventofcode.com/2025/day/1

import argparse

def wrapping_decr( value : int, step: int, max : int ):
   count = False
   val = ((value + max) - step) % max

   # If we hit zero...
   if val == 0:
      count = True
   # ... or crossed it, count it
   elif ( 0 != value ) and (value - step) <= 0:
      count = True

   return val, count

def wrapping_incr( value : int, step: int, max : int ):
   count = False
   val   = (value + step) % max

   # If we hit zero...
   if val == 0:
      count = True
   # ... or crossed it, count it
   elif ( 0 != value ) and (value + step) >= max:
      count = True

   return val, count

def process_input( filename: str ) -> None:
   with open( filename ) as f:
      raw_data = f.read()

      lines = raw_data.splitlines()

      count : int = 0
      start : int = 50
      max   : int = 100
      current : int = start
      step : int = 0
      crossed_or_hit_zero : bool = True

      for ln in lines:
         step = int(ln[1:])

         # whole rotations will not "move" the dial locations
         # so filter out these whole cycles from the step count
         if step > max:
            count += int(step/max)
            step  %= max

         # now do the partial steps
         if ln[0] == 'L':
            (current,crossed_or_hit_zero) = wrapping_decr(current, step, max)
         elif ln[0] == 'R':
            (current,crossed_or_hit_zero) = wrapping_incr(current, step, max)

         if crossed_or_hit_zero:
            count += 1

      print( "Password is:", count )

if __name__ == "__main__":
   parser = argparse.ArgumentParser( description = 'Day 1a' )
   parser.add_argument( 'filename', type=str, help='Input' )
   args = parser.parse_args()

   process_input( args.filename )
