# Simple GUI for selecting source SD card and destination directiory
# + source directory and destination SD

import tkinter as tk
from tkinter import filedialog
from transfer import take_from_SD, send_to_SD, clear_SD_card
import os
class SDTransferGUI:
    def __init__(self, master):
        self.master = master
        master.title("SD Card Transfer")

        self.label = tk.Label(master, text="Select Source and Destination")
        self.label.pack()

        self.source_button = tk.Button(master, text="Select Source SD Card", command=self.select_source)
        self.source_button.pack()

        self.destination_button = tk.Button(master, text="Select Destination Directory", command=self.select_destination)
        self.destination_button.pack()

        self.transfer_to_button = tk.Button(master, text="Transfer to Destination", command=self.transfer_to)
        self.transfer_to_button.pack()

        self.transfer_from_button = tk.Button(master, text="Transfer from Source", command=self.transfer_from)
        self.transfer_from_button.pack()

        self.clear_button = tk.Button(master, text="Clear SD Card", command=self.clear_sd)
        self.clear_button.pack()

        self.source_path = ""
        self.destination_path = ""

    def select_source(self):
        self.source_path = filedialog.askdirectory()
        print(f"Selected source: {self.source_path}")

    def select_destination(self):
        self.destination_path = filedialog.askdirectory()
        print(f"Selected destination: {self.destination_path}")

    def transfer_to(self):
        if self.source_path and self.destination_path:
            send_to_SD(self.source_path, self.destination_path)
            print("Transfer to destination completed.")
        else:
            print("Please select both source and destination.")

    def transfer_from(self):
        if self.source_path and self.destination_path:
            take_from_SD(self.source_path, self.destination_path)
            print("Transfer from source completed.")
        else:
            print("Please select both source and destination.")

    def clear_sd(self):
        if self.source_path:
            res = clear_SD_card(self.source_path)
            print("SD card cleared." if res else "Card not cleared")
        else:
            print("Please select the source SD card.")
if __name__ == "__main__":
    root = tk.Tk()
    gui = SDTransferGUI(root)
    root.mainloop()

