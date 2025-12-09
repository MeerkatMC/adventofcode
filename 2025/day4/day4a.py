#!/usr/bin/env python3
# --- Day 4: Printing Department ---
# https://adventofcode.com/2025/day/4

import argparse

def num_adj_rolls( col: int, rp: list[str] | None, rn: list[str] | None, rc: list[str] ) -> int:
   count : int = 0

   #print( f"Checking col {col} with rp {rp}, rc {rc}, rn {rn}" )

   if rp != None:
      if col > 0 and rp[col-1] == '@':
         count += 1
      if col < len(rp)-1 and rp[col+1] == '@':
         count += 1
      if rp[col] == '@':
         count += 1
   if rn != None:
      if col > 0 and rn[col-1] == '@':
         count += 1
      if col < len(rn)-1 and rn[col+1] == '@':
         count += 1
      if col < len(rn) and rn[col] == '@':
         count += 1

   if col > 0 and rc[col-1] == '@':
      count += 1
   if col < len(rc)-1 and rc[col+1] == '@':
      count += 1

   return count

def check_adjacent_rolls( row: int, rows : list[str], limit: int ) -> int:
   count : int = 0
   rp : list[str] | None = None
   rc : list[str] | None = None
   rn : list[str] | None = None

   # If first row - just check current and next rows
   if 0 == row:
      rc = rows[row]
      rn = rows[row+1]
   # If last row - just check current and last rows
   elif (len(rows)-1) == row:
      rp = rows[row-1]
      rc = rows[row]
   # else check current, last and next
   else:
      rp = rows[row-1]
      rc = rows[row]
      rn = rows[row+1]

   for c in range( 0, len(rc) ):
      if ( rc[c] == '@' ):
         num_adj = num_adj_rolls( c, rp, rn, rc )
         #print ( f"Row {row} Col {c} has {num_adj} adjacent rolls" )
         if num_adj < 4:
            #print( f"Row {row} Col {c} is accessible" )
            count += 1

   return count

def process_input( filename: str ) -> None:
   with open( filename ) as f:
      raw_data = f.read()
      rows     = raw_data.splitlines()

      # basically minesweeper:- how many rolls are in the surrounding 8 spaces for a given roll.
      # IF < 4 then count.

      count : int = 0
      for y in range( 0, len(rows) ):
         count += check_adjacent_rolls( y, rows, 4 )

      print( f"Number of rolls: {count}" )

if __name__ == "__main__":
   parser = argparse.ArgumentParser( description = 'Day 4a' )
   parser.add_argument( 'filename', type=str, help='Input' )
   args = parser.parse_args()

   process_input( args.filename )

