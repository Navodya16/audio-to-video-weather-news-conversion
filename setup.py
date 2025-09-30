import sys
import os
from cx_Freeze import setup, Executable

# ADD FILES
files = ['icon.ico','themes/','AutoHamnosys/','APIs/','Files/','Ham2Sig/','signDB_meta/','static/','templates/',]

# TARGET
target = Executable(
    script="main.py",
    base="Win32GUI",
    icon="icon.ico"
)

# SETUP CX FREEZE
setup(
    name = "Sawan Deaf Supportive Solutions",
    version = "0.0.1",
    description = "Collection of software solutions for Sri Lankan Deaf Community",
    author = "Pasindu Ranasinghe",
    options = {'build_exe' : {'include_files' : files}},
    executables = [target]
    
)
