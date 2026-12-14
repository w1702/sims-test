"""Compile load_alarm.py and package it as load_alarm.ts4script.

Run with Python 3.7 (the game's version), e.g.:
    py -3.7 build.py
"""
import os
import py_compile
import sys
import zipfile

if sys.version_info[:2] != (3, 7):
    sys.exit('Please run this with Python 3.7 (you are on %d.%d).' % sys.version_info[:2])

SOURCE = 'load_alarm.py'
PYC = 'load_alarm.pyc'
OUTPUT = 'load_alarm.ts4script'

py_compile.compile(SOURCE, cfile=PYC, optimize=2, doraise=True)

with zipfile.ZipFile(OUTPUT, 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.write(PYC, os.path.basename(PYC))

os.remove(PYC)
print('Built', OUTPUT)
print('Copy it to Documents/Electronic Arts/The Sims 4/Mods/')
