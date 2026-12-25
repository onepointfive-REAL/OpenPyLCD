import tkinter as tk
from tkinter import ttk


class CharacterCreator:
    def __init__(self, root):
        self.root = root
        self.root.title("OpenPyLCD Character Creator")
        self.root.resizable(False, False)

        self.pixels = [[False for x in range(5)] for y in range(8)]
        self.buttons = []

        self.build_ui()
        self.update_output()

    def build_ui(self):
        main = ttk.Frame(root, padding=15)
        main.pack()

        ttk.Label(
            main,
            text="OpenPyLCD Character Creator",
            font=("Arial", 16, "bold")
        ).pack(pady=(0, 15))

        editor = ttk.Frame(main)
        editor.pack()

        for y in range(8):
            row = []

            for x in range(5):
                button = tk.Button(
                    editor,
                    width=4,
                    height=2,
                    bg="#263445",
                    activebackground="#52677e",
                    relief="flat",
                    command=lambda x=x, y=y: self.toggle(x, y)
                )

                button.grid(row=y, column=x, padx=3, pady=3)
                row.append(button)

            self.buttons.append(row)

        controls = ttk.Frame(main)
        controls.pack(pady=12)

        ttk.Button(
            controls,
            text="Clear",
            command=self.clear
        ).grid(row=0, column=0, padx=3)

        ttk.Button(
            controls,
            text="Reverse",
            command=self.invert
        ).grid(row=0, column=1, padx=3)

        directions = ttk.LabelFrame(main, text="Move")
        directions.pack(pady=5)

        ttk.Button(
            directions,
            text="↑",
            command=lambda: self.move(0, -1)
        ).grid(row=0, column=1)

        ttk.Button(
            directions,
            text="←",
            command=lambda: self.move(-1, 0)
        ).grid(row=1, column=0)

        ttk.Button(
            directions,
            text="→",
            command=lambda: self.move(1, 0)
        ).grid(row=1, column=2)

        ttk.Button(
            directions,
            text="↓",
            command=lambda: self.move(0, 1)
        ).grid(row=2, column=1)

        ttk.Label(main, text="Python Code").pack(pady=(12, 3))

        self.output = tk.Text(
            main,
            width=42,
            height=10,
            font=("Consolas", 10)
        )
        self.output.pack()

        bottom = ttk.Frame(main)
        bottom.pack(pady=10)

        ttk.Button(
            bottom,
            text="Copy Python Code",
            command=self.copy_code
        ).pack(side="left", padx=4)

        ttk.Button(
            bottom,
            text="Update",
            command=self.update_output
        ).pack(side="left", padx=4)

    def toggle(self, x, y):
        self.pixels[y][x] = not self.pixels[y][x]
        self.update_output()

    def clear(self):
        self.pixels = [[False for x in range(5)] for y in range(8)]
        self.update_output()

    def invert(self):
        self.pixels = [
            [not pixel for pixel in row]
            for row in self.pixels
        ]
        self.update_output()

    def move(self, dx, dy):
        new_pixels = [[False for x in range(5)] for y in range(8)]

        for y in range(8):
            for x in range(5):
                new_x = x + dx
                new_y = y + dy

                if 0 <= new_x < 5 and 0 <= new_y < 8:
                    new_pixels[new_y][new_x] = self.pixels[y][x]

        self.pixels = new_pixels
        self.update_output()

    def get_values(self):
        values = []

        for row in self.pixels:
            value = 0

            for x, pixel in enumerate(row):
                if pixel:
                    value |= 1 << (4 - x)

            values.append(value)

        return values

    def update_output(self):
        values = self.get_values()

        for y in range(8):
            for x in range(5):
                self.buttons[y][x].configure(
                    bg="#4A90D9" if self.pixels[y][x] else "#263445"
                )

        code = "character = [\n"

        for value in values:
            code += f"    0b{value:05b},\n"

        code += "]\n\n"
        code += "lcd.create_char(0, character)\n"
        code += "lcd.write_char(0)"

        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, code)

    def copy_code(self):
        code = self.output.get("1.0", tk.END).strip()

        self.root.clipboard_clear()
        self.root.clipboard_append(code)
        self.root.update()


if __name__ == "__main__":
    root = tk.Tk()
    app = CharacterCreator(root)
    root.mainloop()