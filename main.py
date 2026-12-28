# ========================= IMPORT MODULES =========================

import tkinter as tk
from tkinter import filedialog, messagebox


# ========================= MAIN WINDOW ============================

root = tk.Tk()
root.title("Untitled - Simple Text Editor")
root.geometry("800x600")
root.minsize(500, 350)

current_file = None


# ========================= TEXT AREA ==============================

text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 14),
    undo=True
)

text.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)


# ========================= SCROLLBAR ==============================

scrollbar = tk.Scrollbar(
    root,
    command=text.yview
)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text.config(yscrollcommand=scrollbar.set)


# ========================= HELPER FUNCTIONS =======================

def update_title():
    """Update the application window title."""

    if current_file:
        file_name = current_file.split("/")[-1]
    else:
        file_name = "Untitled"

    root.title(f"{file_name} - Simple Text Editor")


def confirm_changes():
    """Confirm whether unsaved changes should be saved."""

    if not text.edit_modified():
        return True

    choice = messagebox.askyesnocancel(
        "Unsaved Changes",
        "Do you want to save your changes?"
    )

    if choice is None:
        return False

    if choice:
        return save_file()

    return True


# ========================= FILE FUNCTIONS =========================

def new_file(event=None):
    """Create a new empty document."""

    global current_file

    if not confirm_changes():
        return

    text.delete("1.0", tk.END)

    current_file = None

    text.edit_modified(False)

    update_title()


def open_file(event=None):
    """Open an existing text file."""

    global current_file

    if not confirm_changes():
        return

    file_path = filedialog.askopenfilename(
        title="Open Text File",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        text.delete("1.0", tk.END)
        text.insert("1.0", content)

        current_file = file_path

        text.edit_modified(False)

        update_title()

    except (OSError, UnicodeError) as error:
        messagebox.showerror(
            "Open Error",
            f"Unable to open the file.\n\n{error}"
        )


def save_file(event=None):
    """Save the current document."""

    global current_file

    if not current_file:
        return save_as_file()

    try:
        with open(current_file, "w", encoding="utf-8") as file:
            file.write(text.get("1.0", "end-1c"))

        text.edit_modified(False)

        update_title()

        return True

    except (OSError, UnicodeError) as error:
        messagebox.showerror(
            "Save Error",
            f"Unable to save the file.\n\n{error}"
        )

        return False


def save_as_file(event=None):
    """Save the document with a new file name."""

    global current_file

    file_path = filedialog.asksaveasfilename(
        title="Save Text File",
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return False

    previous_file = current_file
    current_file = file_path

    if save_file():
        messagebox.showinfo(
            "File Saved",
            "Your file has been saved successfully."
        )

        return True

    current_file = previous_file

    return False


def exit_application(event=None):
    """Close the application safely."""

    if confirm_changes():
        root.destroy()


# ========================= MENU BAR ===============================

menu_bar = tk.Menu(root)

root.config(menu=menu_bar)


# ========================= FILE MENU ==============================

file_menu = tk.Menu(
    menu_bar,
    tearoff=0
)

menu_bar.add_cascade(
    label="File",
    menu=file_menu
)

file_menu.add_command(
    label="New",
    command=new_file,
    accelerator="Ctrl+N"
)

file_menu.add_command(
    label="Open",
    command=open_file,
    accelerator="Ctrl+O"
)

file_menu.add_separator()

file_menu.add_command(
    label="Save",
    command=save_file,
    accelerator="Ctrl+S"
)

file_menu.add_command(
    label="Save As",
    command=save_as_file,
    accelerator="Ctrl+Shift+S"
)

file_menu.add_separator()

file_menu.add_command(
    label="Exit",
    command=exit_application
)


# ========================= EDIT MENU ==============================

edit_menu = tk.Menu(
    menu_bar,
    tearoff=0
)

menu_bar.add_cascade(
    label="Edit",
    menu=edit_menu
)

edit_menu.add_command(
    label="Undo",
    command=lambda: text.event_generate("<<Undo>>"),
    accelerator="Ctrl+Z"
)

edit_menu.add_command(
    label="Redo",
    command=lambda: text.event_generate("<<Redo>>"),
    accelerator="Ctrl+Y"
)

edit_menu.add_separator()

edit_menu.add_command(
    label="Cut",
    command=lambda: text.event_generate("<<Cut>>"),
    accelerator="Ctrl+X"
)

edit_menu.add_command(
    label="Copy",
    command=lambda: text.event_generate("<<Copy>>"),
    accelerator="Ctrl+C"
)

edit_menu.add_command(
    label="Paste",
    command=lambda: text.event_generate("<<Paste>>"),
    accelerator="Ctrl+V"
)


# ========================= KEYBOARD SHORTCUTS =====================

root.bind("<Control-n>", new_file)
root.bind("<Control-o>", open_file)
root.bind("<Control-s>", save_file)
root.bind("<Control-Shift-S>", save_as_file)


# ========================= CLOSE HANDLER ==========================

root.protocol(
    "WM_DELETE_WINDOW",
    exit_application
)


# ========================= RUN APPLICATION ========================

text.edit_modified(False)

root.mainloop()