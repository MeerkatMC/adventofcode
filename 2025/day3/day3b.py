#!/usr/bin/env python3
# --- Day 3: Lobby ---
# https://adventofcode.com/2025/day/3

import argparse

def find_max_jolt( s: str, limit: int, left_to_find: int ):
   i   : int = 0
   next : str = ""
   max : int = int(s[i])
   i += 1
   next = s[i:]

   while i < (limit - left_to_find):
      new = int(s[i])
      i+=1

      if ( new > max ):
         next = s[i:]
         max  = new

   return (str(max),next)

def process_input( filename: str ) -> None:
   with open( filename ) as f:
      raw_data = f.read()

      banks = raw_data.splitlines()
      jolts : list = []
      batteries_to_find : int = 12

      remaining : int = 11
      b : list = [None] * batteries_to_find

      # Get the 12 batteries that produce the max jolt
      for bank in banks:
         next = bank
         for i in range(batteries_to_find):
            (b[i],next) = find_max_jolt( next, len(next), (batteries_to_find-1) - i )

         jolt = "".join(b)
         jolts.append(int(jolt))

      total : int = 0
      print( "jolts:", jolts )
      for jolt in jolts:
         total += jolt

      print( "Total Jolts was: ", total )

if __name__ == "__main__":
   parser = argparse.ArgumentParser( description = 'Day 3b' )
   parser.add_argument( 'filename', type=str, help='Input' )
   args = parser.parse_args()

   process_input( args.filename )
