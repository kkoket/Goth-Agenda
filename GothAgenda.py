import tkinter as tk
import json
import os
import time
from datetime import datetime, time as dtime, timedelta
from zoneinfo import ZoneInfo  # on Windows, install with: pip install tzdata

ROME = ZoneInfo(“Europe/Rome”)

def next_rome_midnight():
    “””Timestamp of the next midnight (00:00) in Rome time.”””
    now = datetime.now(ROME)
    tomorrow = now.date() + timedelta(days=1)
    return datetime.combine(tomorrow, dtime.min, tzinfo=ROME).timestamp()

DATA_FILE = os.path.join(os.path.expanduser(“~”), “goth_planning.json”)
SLOTS = 5

root = tk.Tk()
root.title(“Goth Planning”)
root.geometry(“420x600”)
root.resizable(False, False)
root.attributes(“-topmost”, True)
root.configure(bg=“#E2DDE7”)

title = tk.Frame(root, bg=“#3A3A52”, height=60)
title.pack(fill=“x”)
title.pack_propagate(False)

fill = tk.Frame(root, bg=“#716879”, height=60)
fill.pack(fill=“x”)
fill.pack_propagate(False)

end = tk.Frame(root, bg=“#E2DDE7”, height=60)
end.pack(side=“bottom”, fill=“x”)
end.pack_propagate(False)

list_area = tk.Frame(root, bg=“#AAA2B3”)
list_area.pack(fill=“both”, expand=True)
list_area.pack_propagate(False)

tk.Label(title, bg=“#3A3A52”, fg=“#E2DDE7”, text=“GOTH PLANNING”,
         font=(“Arial”, 16, “bold”)).pack(expand=True, fill=“x”)

timer_label = tk.Label(end, bg=“#E2DDE7”, fg=“#3A3A52”,
                       font=(“Arial”, 11))
timer_label.pack(expand=True)

input_frame = tk.Frame(fill, bg=“#716879”, height=60)
input_frame.pack(fill=“x”)
input_frame.pack_propagate(False)

task_entry = tk.Entry(input_frame, font=
