#!/usr/bin/env python3
#--- Day 2: Gift Shop ---
# https://adventofcode.com/2025/day/2

import argparse

def check_by_group( s: str, group_size: int, l: list ) -> bool:
   handled = True
   i : int = 0

   if ( len(s) < (2 * group_size)) or ( len(s) % group_size != 0 ):
      return False

   # Get the initial check value
   check = s[0:group_size]
   i += group_size

   while i < len(s):
      val = s[i:(i+group_size)]
      i += group_size

      if check != val:
         handled = False
         break

   if handled:
      l.append( int(s) )

   return handled

def look_for_repeats_in_value( value: str, l : list ) -> None:
   done = check_by_group( value, 6, l )
   if not done:
      done = check_by_group( value, 5, l )
   if not done:
      done = check_by_group( value, 4, l )
   if not done:
      done = check_by_group( value, 3, l )
   if not done:
      done = check_by_group( value, 2, l )
   if not done:
      check_by_group( value, 1, l )

def process_input( filename: str ) -> None:
   with open( filename ) as f:
      raw_data = f.read()

      lines = raw_data.split( sep=',')
      invalid_ids : list = []

      for ln in lines:
         (start,end) = ln.split(sep='-')
         for v in range( int(start), int(end)+1 ):
            look_for_repeats_in_value( str(v), invalid_ids )

      total : int = 0
      print( "invalid ids:", invalid_ids )
      for invalid in invalid_ids:
         total += invalid

      print( "Total was: ", total )

if __name__ == "__main__":
   parser = argparse.ArgumentParser( description = 'Day 2b' )
   parser.add_argument( 'filename', type=str, help='Input' )
   args = parser.parse_args()

   process_input( args.filename )
