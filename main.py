import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageTk
from generator import generate_qr, save_qr
from scanner import scan_image, scan_webcam


# Keep generated files beside the project, even when launched from another folder.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "generated_qr")
os.makedirs(OUTPUT_DIR, exist_ok=True)


class QRCodeApp:
    BG = "#F3F6FB"
    SURFACE = "#FFFFFF"
    NAVY = "#14213D"
    BLUE = "#2563EB"
    BLUE_DARK = "#1D4ED8"
    GREEN = "#15803D"
    GREEN_DARK = "#166534"
    TEXT = "#172033"
    MUTED = "#64748B"
    BORDER = "#DCE3EE"

    def __init__(self, root):
        self.root = root
        self.root.title("QR Studio | Generator & Scanner")
        self.root.geometry("940x760")
        self.root.minsize(760, 650)
        self.root.configure(bg=self.BG)

        self.generated_image = None
        self.qr_preview = None

        self._configure_styles()
        self._build_header()
        self._build_tabs()
        self._build_footer()

    def _configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "TNotebook",
            background=self.BG,
            borderwidth=0,
            tabmargins=(0, 0, 0, 0),
        )
        style.configure(
            "TNotebook.Tab",
            background="#E5EAF2",
            foreground=self.MUTED,
            padding=(24, 12),
            font=("Segoe UI", 10, "bold"),
            borderwidth=0,
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", self.SURFACE)],
            foreground=[("selected", self.BLUE)],
        )
        style.configure(
            "TEntry",
            padding=(12, 10),
            fieldbackground=self.SURFACE,
            font=("Segoe UI", 11),
        )
        style.configure(
            "TButton",
            padding=(14, 10),
            font=("Segoe UI", 10, "bold"),
            borderwidth=0,
        )
        style.configure(
            "Primary.TButton",
            background=self.BLUE,
            foreground="white",
        )
        style.map(
            "Primary.TButton",
            background=[("active", self.BLUE_DARK)],
        )
        style.configure(
            "Success.TButton",
            background=self.GREEN,
            foreground="white",
        )
        style.map(
            "Success.TButton",
            background=[("active", self.GREEN_DARK)],
        )
        style.configure(
            "Quiet.TButton",
            background="#E9EEF5",
            foreground=self.TEXT,
        )
        style.map(
            "Quiet.TButton",
            background=[("active", "#DDE5EF")],
        )

    def _build_header(self):
        header = tk.Frame(self.root, bg=self.NAVY, padx=34, pady=22)
        header.pack(fill="x")

        tk.Label(
            header,
            text="QR STUDIO",
            bg=self.NAVY,
            fg="#93C5FD",
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Create and scan QR codes",
            bg=self.NAVY,
            fg="white",
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="w", pady=(5, 3))

        tk.Label(
            header,
            text="Turn text, links, and images into quick, shareable QR codes.",
            bg=self.NAVY,
            fg="#CBD5E1",
            font=("Segoe UI", 10),
        ).pack(anchor="w")

    def _build_tabs(self):
        shell = tk.Frame(self.root, bg=self.BG, padx=30, pady=24)
        shell.pack(fill="both", expand=True)

        self.notebook = ttk.Notebook(shell)
        self.notebook.pack(fill="both", expand=True)

        self.generator_tab = tk.Frame(
            self.notebook,
            bg=self.SURFACE,
            padx=30,
            pady=25,
        )
        self.scanner_tab = tk.Frame(
            self.notebook,
            bg=self.SURFACE,
            padx=30,
            pady=25,
        )

        self.notebook.add(self.generator_tab, text="  Generate  ")
        self.notebook.add(self.scanner_tab, text="  Scan  ")

        self._build_generator()
        self._build_scanner()
        self.notebook.select(self.generator_tab)

    def _section_heading(self, parent, eyebrow, title, description):
        tk.Label(
            parent,
            text=eyebrow.upper(),
            bg=self.SURFACE,
            fg=self.BLUE,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w")

        tk.Label(
            parent,
            text=title,
            bg=self.SURFACE,
            fg=self.TEXT,
            font=("Segoe UI", 19, "bold"),
        ).pack(anchor="w", pady=(5, 4))

        tk.Label(
            parent,
            text=description,
            bg=self.SURFACE,
            fg=self.MUTED,
            font=("Segoe UI", 10),
            wraplength=720,
            justify="left",
        ).pack(anchor="w", pady=(0, 18))

    def _build_generator(self):
        self._section_heading(
            self.generator_tab,
            "QR generator",
            "Make a QR code",
            "Enter text, a website link, or contact details. Your preview will appear below.",
        )

        self.input_box = ttk.Entry(self.generator_tab)
        self.input_box.pack(fill="x", pady=(0, 12), ipady=2)
        self.input_box.bind(
            "<Return>",
            lambda _event: self.create_qr(),
        )

        self.preview_card = tk.Frame(
            self.generator_tab,
            bg="#F8FAFC",
            highlightbackground=self.BORDER,
            highlightthickness=1,
            height=230,
        )
        self.preview_card.pack(
            fill="both",
            expand=True,
            pady=(2, 16),
        )
        self.preview_card.pack_propagate(False)

        self.preview_label = tk.Label(
            self.preview_card,
            text="Your QR preview will appear here",
            bg="#F8FAFC",
            fg=self.MUTED,
            font=("Segoe UI", 10),
        )
        self.preview_label.pack(expand=True)

        actions = tk.Frame(self.generator_tab, bg=self.SURFACE)
        actions.pack(fill="x")

        ttk.Button(
            actions,
            text="Generate QR code",
            style="Primary.TButton",
            command=self.create_qr,
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            actions,
            text="Save image",
            style="Success.TButton",
            command=self.save_generated_qr,
        ).pack(side="left", padx=8)

        ttk.Button(
            actions,
            text="Clear",
            style="Quiet.TButton",
            command=self.clear_generator,
        ).pack(side="right")

    def _build_scanner(self):
        self._section_heading(
            self.scanner_tab,
            "QR scanner",
            "Read a QR code",
            "Choose an image that contains a QR code, or use your webcam to scan one.",
        )

        result_card = tk.Frame(
            self.scanner_tab,
            bg="#F8FAFC",
            highlightbackground=self.BORDER,
            highlightthickness=1,
        )
        result_card.pack(
            fill="both",
            expand=True,
            pady=(0, 16),
        )

        self.result_box = tk.Text(
            result_card,
            height=10,
            wrap="word",
            bg="#F8FAFC",
            fg=self.TEXT,
            insertbackground=self.TEXT,
            relief="flat",
            borderwidth=0,
            font=("Segoe UI", 11),
            padx=16,
            pady=14,
        )
        self.result_box.pack(fill="both", expand=True)

        actions = tk.Frame(self.scanner_tab, bg=self.SURFACE)
        actions.pack(fill="x")

        ttk.Button(
            actions,
            text="Upload QR image",
            style="Primary.TButton",
            command=self.upload_and_scan,
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            actions,
            text="Scan with webcam",
            style="Success.TButton",
            command=self.webcam_scan,
        ).pack(side="left", padx=8)

        ttk.Button(
            actions,
            text="Copy result",
            style="Quiet.TButton",
            command=self.copy_result,
        ).pack(side="left", padx=8)

        ttk.Button(
            actions,
            text="Clear",
            style="Quiet.TButton",
            command=self.clear_scanner,
        ).pack(side="right")

    def _build_footer(self):
        # Frame padding takes a single number; pack() supports a top/bottom tuple.
        footer = tk.Frame(self.root, bg=self.BG, padx=30, pady=0)
        footer.pack(fill="x", pady=(0, 12))

        tk.Label(
            footer,
            text="Made with Python · Tkinter · OpenCV",
            bg=self.BG,
            fg=self.MUTED,
            font=("Segoe UI", 9),
        ).pack(side="left")

        tk.Label(
            footer,
            text="Your files stay on your computer",
            bg=self.BG,
            fg=self.MUTED,
            font=("Segoe UI", 9),
        ).pack(side="right")

    def create_qr(self):
        data = self.input_box.get().strip()

        if not data:
            messagebox.showwarning(
                "Enter some text",
                "Type text or a URL before generating a QR code.",
                parent=self.root,
            )
            self.input_box.focus_set()
            return

        try:
            self.generated_image = generate_qr(data)
            preview = self.generated_image.copy()
            preview.thumbnail((210, 210), Image.Resampling.LANCZOS)
            self.qr_preview = ImageTk.PhotoImage(preview)
            self.preview_label.config(image=self.qr_preview, text="")
        except ValueError as error:
            messagebox.showwarning(
                "Could not create QR code",
                str(error),
                parent=self.root,
            )
        except Exception as error:
            messagebox.showerror(
                "QR generation failed",
                f"Something went wrong:\n{error}",
                parent=self.root,
            )

    def save_generated_qr(self):
        if self.generated_image is None:
            messagebox.showwarning(
                "No QR code yet",
                "Generate a QR code before saving it.",
                parent=self.root,
            )
            return

        filename = filedialog.asksaveasfilename(
            parent=self.root,
            title="Save QR code",
            initialdir=OUTPUT_DIR,
            initialfile="my_qr_code.png",
            defaultextension=".png",
            filetypes=[("PNG image", "*.png")],
        )

        if not filename:
            return

        try:
            save_qr(self.generated_image, filename)
            messagebox.showinfo(
                "Saved",
                f"QR code saved to:\n{filename}",
                parent=self.root,
            )
        except Exception as error:
            messagebox.showerror(
                "Could not save QR code",
                str(error),
                parent=self.root,
            )

    def clear_generator(self):
        self.input_box.delete(0, tk.END)
        self.generated_image = None
        self.qr_preview = None
        self.preview_label.config(
            image="",
            text="Your QR preview will appear here",
        )
        self.input_box.focus_set()

    def _show_result(self, result):
        self.result_box.delete("1.0", tk.END)
        self.result_box.insert(tk.END, str(result))

    def upload_and_scan(self):
        filename = filedialog.askopenfilename(
            parent=self.root,
            title="Choose a QR code image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("All files", "*.*"),
            ],
        )

        if not filename:
            return

        try:
            result = scan_image(filename)
            self._show_result(
                result if result else "No QR code was found in that image."
            )
        except Exception as error:
            messagebox.showerror(
                "Image scan failed",
                str(error),
                parent=self.root,
            )

    def webcam_scan(self):
        self.root.withdraw()

        try:
            result = scan_webcam()
        except Exception as error:
            messagebox.showerror(
                "Webcam scan failed",
                str(error),
                parent=self.root,
            )
            return
        finally:
            self.root.deiconify()

        if result:
            self._show_result(result)

    def copy_result(self):
        result = self.result_box.get("1.0", tk.END).strip()

        if not result:
            messagebox.showwarning(
                "Nothing to copy",
                "Scan a QR code first.",
                parent=self.root,
            )
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(result)
        self.root.update()

        messagebox.showinfo(
            "Copied",
            "The scan result was copied to the clipboard.",
            parent=self.root,
        )

    def clear_scanner(self):
        self.result_box.delete("1.0", tk.END)


def main():
    root = tk.Tk()
    QRCodeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()