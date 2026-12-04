# Goth Planning

A minimal, always-on-top daily planner built with Python and Tkinter. Keep track of up to five tasks for the day: they reset automatically at midnight (Europe/Rome time), and a live countdown shows how long until the next reset.

![Goth Planning screenshot](screengothplanning.png)

## Features

- Five task slots for your daily to-dos
- Add tasks by typing in the input field and pressing Enter or clicking “Add task”
- Check off tasks as you complete them; state is saved immediately
- Automatic daily reset at 00:00 Europe/Rome time
- Live countdown to the next reset
- Always on top so your planner stays visible while you work
- Persistent storage: tasks and progress are saved to a JSON file in your home directory

## Requirements

- Python 3.9 or newer (required for `zoneinfo`)
- Tkinter (included with most Python installers)
- On Windows, the timezone database package:

```bash
pip install tzdata
