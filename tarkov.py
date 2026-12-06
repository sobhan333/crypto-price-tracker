import tkinter as tk
from tkinter import ttk

def analyze_stash():
    """Simulate stash analysis and display results."""
    # Example data (replace with actual logic)
    results = [
        ("Salewa", 5, 8, 3),
        ("Bolts", 10, 15, 5),
    ]

    # Clear previous results
    for widget in result_frame.winfo_children():
        widget.destroy()

    if not results:
        ttk.Label(result_frame, text="No extra items to sell.", style="TLabel").pack()
        return

    # Create a table-like structure
    headers = ["Item", "Required", "Have", "Extra to Sell"]
    for i, header in enumerate(headers):
        ttk.Label(result_frame, text=header, style="Header.TLabel").grid(row=0, column=i, padx=5, pady=5)

    for row, (item_name, required, have, extra) in enumerate(results, start=1):
        ttk.Label(result_frame, text=item_name, style="TLabel").grid(row=row, column=0, padx=5, pady=5)
        ttk.Label(result_frame, text=str(required), style="TLabel").grid(row=row, column=1, padx=5, pady=5)
        ttk.Label(result_frame, text=str(have), style="TLabel").grid(row=row, column=2, padx=5, pady=5)
        ttk.Label(result_frame, text=str(extra), style="TLabel").grid(row=row, column=3, padx=5, pady=5)

def main():
    """Main function to set up and run the GUI."""
    global result_frame

    # Create the GUI
    root = tk.Tk()
    root.title("Tarkov Stash Helper")

    # Styling
    style = ttk.Style()
    style.configure("TLabel", font=("Arial", 12))
    style.configure("Header.TLabel", font=("Arial", 12, "bold"))

    # Analyze Button
    analyze_button = ttk.Button(root, text="Analyze Stash", command=analyze_stash)
    analyze_button.pack(pady=10)

    # Results Frame
    result_frame = ttk.Frame(root)
    result_frame.pack(pady=10)

    # Run the GUI
    root.mainloop()

if __name__ == "__main__":
    main()