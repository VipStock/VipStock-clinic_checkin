'''Clinic Check-In Manager: tracks patients using a hash table, queue, and stack.

Author: Elizabeth Stockbauer


Copyright : This is my own original work
based on specifications issued by our instructor
Academic Honesty: I attest that this is my original work.
I have not used unauthorized source code, either modified or
unmodified, nor used generative AI as a final draft.
I have not given other fellow student(s) access to my program.
'''

import tkinter as tk
from clinic_manager import ClinicManager
from clinic_gui import ClinicGUI


def main():
    root = tk.Tk()
    manager = ClinicManager()
    ClinicGUI(root, manager)
    root.mainloop()


if __name__ == "__main__":
    main()
