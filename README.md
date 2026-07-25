# Student Grade Tracker

A command-line student grade management system built with Python, NumPy, and Pandas. Track grades, view statistics, and persist data between sessions using CSV.

## Features
- Add students and record grades per subject
- View all students with individual grades and averages
- Class statistics: average, top student, failing students
- Save and load data from CSV using Pandas
- NumPy-powered statistics: mean, max, min

## How to run
pip3 install numpy pandas
python3 student_grade_tracker.py

## Tech stack
- Python 3.11
- NumPy — statistics (mean, max, min)
- Pandas — CSV save and load
- OOP: Student class + GradeTracker manager class

## Project structure
- Student class: stores name and grades, computes average/highest/lowest
- GradeTracker class: manages all students, class statistics, CSV persistence