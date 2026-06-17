import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()

root.geometry("1500x850")
root.title("Missing Person Identification System")

# COLORS

BG_COLOR = "#0f172a"
SIDEBAR_COLOR = "#111827"
CARD_COLOR = "#1e293b"

BLUE = "#2563eb"
BLUE_HOVER = "#1d4ed8"

TEXT = "white"
SUBTEXT = "#94a3b8"

# GLOBALS

main_frame = None
content_frame = None
opened_menu = None