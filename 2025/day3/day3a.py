#!/usr/bin/env python3
# --- Day 3: Lobby ---
# https://adventofcode.com/2025/day/3

import argparse

def find_max_jolt( s: str, limit: int ):
   i   : int = 0
   next : str = ""
   max : int = int(s[i])
   i += 1
   next = s[i:]

   while i < limit:
      new = int(s[i])
      i+=1

      if ( new > max ):
         next = s[i:]
         max = new

   return (str(max),next)

def process_input( filename: str ) -> None:
   with open( filename ) as f:
      raw_data = f.read()

      banks = raw_data.splitlines()
      jolts : list = []

      # Get the 2 batteries that produce the max jolt
      for bank in banks:
         (max,next) = find_max_jolt( bank, len(bank)-1 )
         (other,_)  = find_max_jolt( next, len(next) )
         jolt = "".join([max,other])
         jolts.append(int(jolt))

      total : int = 0
      print( "jolts:", jolts )
      for jolt in jolts:
         total += jolt

      print( "Total Jolts was: ", total )

if __name__ == "__main__":
   parser = argparse.ArgumentParser( description = 'Day 3a' )
   parser.add_argument( 'filename', type=str, help='Input' )
   args = parser.parse_args()

   process_input( args.filename )
