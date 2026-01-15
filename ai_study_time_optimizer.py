import tkinter as tk
from tkinter import ttk, messagebox


class AIStudyTimeOptimizer:
    """
    AI-Based Study Time Optimizer
    """

    def __init__(self, root):
        self.root = root
        self.root.title("AI Study Time Optimizer")
        self.root.geometry("520x550")
        self.root.resizable(False, False)

        self._build_ui()

    def _build_ui(self):
        title = tk.Label(
            self.root,
            text="AI Study Time Optimizer",
            font=("Segoe UI", 18, "bold"),
            fg="#2c3e50"
        )
        title.pack(pady=15)

        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        # Inputs
        ttk.Label(frame, text="Subjects (comma separated):").grid(row=0, column=0, sticky="w")
        self.subjects_entry = ttk.Entry(frame, width=30)
        self.subjects_entry.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Difficulty (1-5 per subject):").grid(row=1, column=0, sticky="w")
        self.difficulty_entry = ttk.Entry(frame, width=30)
        self.difficulty_entry.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Hours Available per Day:").grid(row=2, column=0, sticky="w")
        self.hours_entry = ttk.Entry(frame, width=30)
        self.hours_entry.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Days Left for Exam:").grid(row=3, column=0, sticky="w")
        self.days_entry = ttk.Entry(frame, width=30)
        self.days_entry.grid(row=3, column=1, pady=5)

        ttk.Button(
            frame,
            text="Generate AI Study Plan",
            command=self.generate_plan
        ).grid(row=4, column=0, columnspan=2, pady=15)

        self.output = tk.Text(
            self.root,
            height=12,
            width=60,
            font=("Segoe UI", 10),
            wrap="word"
        )
        self.output.pack(padx=20, pady=10)

    def generate_plan(self):
        try:
            subjects = [s.strip() for s in self.subjects_entry.get().split(",")]
            difficulties = list(map(int, self.difficulty_entry.get().split(",")))
            hours_per_day = float(self.hours_entry.get())
            days_left = int(self.days_entry.get())

            if len(subjects) != len(difficulties):
                raise ValueError

            total_weight = sum(difficulties)
            total_hours = hours_per_day * days_left

            self.output.delete("1.0", tk.END)
            self.output.insert(tk.END, "AI Optimized Study Plan\n")
            self.output.insert(tk.END, "-" * 35 + "\n\n")

            for subject, diff in zip(subjects, difficulties):
                allocated_hours = (diff / total_weight) * total_hours
                daily_hours = allocated_hours / days_left

                self.output.insert(
                    tk.END,
                    f"{subject}\n"
                    f"  Difficulty Level : {diff}/5\n"
                    f"  Total Study Time : {allocated_hours:.1f} hrs\n"
                    f"  Daily Study Time : {daily_hours:.1f} hrs/day\n\n"
                )

            self.output.insert(
                tk.END,
                "AI Tip:\nFocus more on high-difficulty subjects early and revise daily.\n"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please ensure all inputs are correct and numeric values match subjects."
            )


def main():
    root = tk.Tk()
    app = AIStudyTimeOptimizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
