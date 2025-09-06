import tkinter as tk
from tkinter import filedialog, messagebox
from utils.merge import merge_pdfs
from utils.split import split_pdf
from utils.text import extract_text
from utils.watermark import add_watermark
from utils.secure import add_password
import os

class PDFToolApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Automation Tool")
        self.root.geometry("500x300")
        self.root.resizable(True, True)
        

        tk.Label(root, text="PDF Automation Tool", font=("Poppins", 20, "bold")).pack(pady=20)

        # Buttons
        tk.Button(root, text="Merge PDFs (Select all files at once)", width=35, command=self.merge_pdfs_ui).pack(pady=5)
        tk.Button(root, text="Split PDF", width=35, command=self.split_pdf_ui).pack(pady=5)
        tk.Button(root, text="Extract Text", width=35, command=self.extract_text_ui).pack(pady=5)
        
        tk.Button(root, text="Add Password", width=35, command=self.password_ui).pack(pady=5)
        tk.Button(root, text="Exit", width=35, command=root.quit).pack(pady=20)

    def merge_pdfs_ui(self):
        files = filedialog.askopenfilenames(title="Select PDF files", filetypes=[("PDF Files", "*.pdf")])
        if not files:
            return
        output = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")])
        if not output:
            return
        result = merge_pdfs(files, output)
        messagebox.showinfo("Merge PDFs", result)

    def split_pdf_ui(self):
        input_pdf = filedialog.askopenfilename(title="Select a PDF file", filetypes=[("PDF Files", "*.pdf")])
        if not input_pdf:
            return
        output_folder = filedialog.askdirectory(title="Select Output Folder")
        if not output_folder:
            return
        result = split_pdf(input_pdf, output_folder)
        messagebox.showinfo("Split PDF", result)

    def extract_text_ui(self):
        input_pdf = filedialog.askopenfilename(title="Select a PDF file", filetypes=[("PDF Files", "*.pdf")])
        if not input_pdf:
            return
        text = extract_text(input_pdf)
        if not text.strip():
            messagebox.showinfo("Extract Text", "No text found in the PDF.")
        else:
            top = tk.Toplevel(self.root)
            top.title("Extracted Text")
            text_box = tk.Text(top, wrap="word", height=20, width=60)
            text_box.pack(padx=10, pady=10)
            text_box.insert("1.0", text[:5000])  # limit preview
            text_box.config(state="disabled")

    def watermark_ui(self):
        input_pdf = filedialog.askopenfilename(title="Select PDF file", filetypes=[("PDF Files", "*.pdf")])
        if not input_pdf:
            return
        watermark_pdf = filedialog.askopenfilename(title="Select Watermark PDF", filetypes=[("PDF Files", "*.pdf")])
        if not watermark_pdf:
            return
        output_pdf = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")])
        if not output_pdf:
            return
        result = add_watermark(input_pdf, watermark_pdf, output_pdf)
        messagebox.showinfo("Add Watermark", result)

    def password_ui(self):
        input_pdf = filedialog.askopenfilename(title="Select PDF file", filetypes=[("PDF Files", "*.pdf")])
        if not input_pdf:
            return
        output_pdf = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")])
        if not output_pdf:
            return

        # Password prompt
        pw_window = tk.Toplevel(self.root)
        pw_window.title("Enter Password")
        tk.Label(pw_window, text="Password:").pack(pady=5)
        pw_entry = tk.Entry(pw_window, show="*")
        pw_entry.pack(pady=5)

        def save_password():
            password = pw_entry.get()
            if not password:
                messagebox.showerror("Error", "Password cannot be empty.")
                return
            result = add_password(input_pdf, output_pdf, password)
            messagebox.showinfo("Add Password", result)
            pw_window.destroy()

        tk.Button(pw_window, text="Apply", command=save_password).pack(pady=10)

# Run app
if __name__ == "__main__":
    root = tk.Tk()
    app = PDFToolApp(root)
    root.mainloop()
