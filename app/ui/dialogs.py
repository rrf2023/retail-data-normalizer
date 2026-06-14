from tkinter import (
    Tk,
    filedialog,
    simpledialog,
    messagebox
)


def _create_hidden_root():
    """
    Create hidden Tkinter root window.
    """
    root = Tk()
    root.withdraw()
    return root


def get_api_key():
    """
    Show popup for API key input.
    """
    root = _create_hidden_root()

    api_key = simpledialog.askstring(
        title="OpenAI API Key",
        prompt="Enter your OpenAI API key:",
        show="*",
        parent=root
    )

    if not api_key or not api_key.strip():
        messagebox.showerror(
            "Missing API Key",
            "No API key entered. The application will close.",
            parent=root
        )
        root.destroy()
        return None

    root.destroy()

    return api_key.strip()


def select_excel_file():
    """
    Open Excel file picker.
    """
    root = _create_hidden_root()

    file_path = filedialog.askopenfilename(
        title="Select Excel file",
        filetypes=[("Excel files", "*.xlsx *.xls")],
        parent=root
    )

    root.destroy()

    return file_path


def show_error(title, message):
    """
    Show error popup.
    """
    root = _create_hidden_root()

    messagebox.showerror(
        title,
        message,
        parent=root
    )

    root.destroy()


def show_success(message):
    """
    Show success popup.
    """
    root = _create_hidden_root()

    messagebox.showinfo(
        "Success",
        message,
        parent=root
    )

    root.destroy()


def show_warning(title, message):
    """
    Show warning popup.
    """
    root = _create_hidden_root()

    messagebox.showwarning(
        title,
        message,
        parent=root
    )

    root.destroy()
