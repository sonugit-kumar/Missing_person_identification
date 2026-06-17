
from components.config import root

def clear_window():

    for widget in root.winfo_children():
        widget.destroy()