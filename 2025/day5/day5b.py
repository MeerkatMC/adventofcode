#!/usr/bin/env python3
# --- Day 5: Cafeteria ---
# https://adventofcode.com/2025/day/5

import argparse

def check_ingredient_in_ranges( ingredient: int, ranges: list[list[int,int]] ) -> bool:
   found: bool = False

   for r in ranges:
      if ingredient >= r[0] and ingredient <= r[1]:
         found = True
         break

   return found

def process_input( filename: str ) -> None:
   with open( filename ) as f:
      lines = f.read().splitlines()

      ranges : list[list[int,int]] = []
      ranges_done : bool = False
      ingredients : list = []
      valid : list = []

      for ln in lines:
         if not ranges_done and ln != '':
            (start,end) = ln.split(sep='-')
            ranges.append( [int(start),int(end)] )
         elif ln == '':
            ranges_done = True
         elif ranges_done and ln != '':
            ingredients.append(int(ln))

      for ingredient in ingredients:
         if check_ingredient_in_ranges( ingredient, ranges ):
            valid.append(ingredient)

      print( f"Valid ingredients: {valid}" )
      print( f"Number of valid ingredients: {len(valid)}" )

if __name__ == "__main__":
   parser = argparse.ArgumentParser( description = 'Day 5b' )
   parser.add_argument( 'filename', type=str, help='Input' )
   args = parser.parse_args()

   process_input( args.filename )

