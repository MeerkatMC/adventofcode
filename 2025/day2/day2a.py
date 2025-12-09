#!/usr/bin/env python3
#--- Day 2: Gift Shop ---
# https://adventofcode.com/2025/day/2

import argparse

def process_input( filename: str ) -> None:
   with open( filename ) as f:
      raw_data = f.read()

      lines = raw_data.split( sep=',')
      invalid_ids : list = []

      for ln in lines:
         (start,end) = ln.split(sep='-')

         test = range( int(start), int(end)+1 )
         for v in test:
            s = str(v)
            size_of_value : int = len(s)
            if size_of_value % 2 == 0:
               h = int(size_of_value/2)
               a : str = s[0:h]
               b : str = s[h:]
               if a == b:
                  invalid_ids.append(v)

      total : int = 0
      print( "invalid ids:", invalid_ids )
      for invalid in invalid_ids:
         total += invalid

      print( "Total was: ", total )

if __name__ == "__main__":
   parser = argparse.ArgumentParser( description = 'Day 2a' )
   parser.add_argument( 'filename', type=str, help='Input' )
   args = parser.parse_args()

   process_input( args.filename )
