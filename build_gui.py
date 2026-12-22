"""
HariOKE PyInstaller Builder
A small Tkinter GUI for building HariOKE into a Windows executable.
"""
from __future__ import annotations

import os
import queue
import shlex
import subprocess
import sys
import threading
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

APP_TITLE = "HariOKE PyInstaller Builder"
OPTIONAL_PACKAGES = [
    "av", "moderngl", "pedalboard", "dawdreamer", "aiortc", "cryptography",
    "soundfile", "imageio_ffmpeg",
]

class Builder(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("820x690")
        self.minsize(700, 590)
        self.configure(padx=16, pady=14)
        self.events = queue.Queue()
        self.worker = None

        self.source = tk.StringVar(value=str(Path(__file__).with_name("HariOKE.py")))
        self.name = tk.StringVar(value="HariOKE")
        self.output = tk.StringVar(value=str(Path(__file__).parent / "dist"))
        self.mode = tk.StringVar(value="onefile")
        self.console = tk.BooleanVar(value=False)
        self.clean = tk.BooleanVar(value=True)
        self.upx = tk.BooleanVar(value=False)
        self.collect_optional = tk.BooleanVar(value=False)
        self.python = tk.StringVar(value=sys.executable)

        self._build_ui()
        self.after(100, self._poll_events)

    def _build_ui(self):
        ttk.Label(self, text="HariOKE Build Studio", font=("Segoe UI", 18, "bold")).pack(anchor="w")
        ttk.Label(self, text="Create a Windows executable with PyInstaller. Build on Windows for a native Windows .exe.",
                  wraplength=760).pack(anchor="w", pady=(2, 14))

        form = ttk.Frame(self)
        form.pack(fill="x")
        self._path_row(form, "Application source", self.source, self._pick_source)
        self._path_row(form, "Output folder", self.output, self._pick_output)
        self._path_row(form, "Python executable", self.python, self._pick_python)

        opts = ttk.LabelFrame(self, text="Build options", padding=12)
        opts.pack(fill="x", pady=12)
        ttk.Label(opts, text="Executable name").grid(row=0, column=0, sticky="w", padx=(0, 8), pady=5)
        ttk.Entry(opts, textvariable=self.name, width=28).grid(row=0, column=1, sticky="w", pady=5)
        ttk.Label(opts, text="Bundle mode").grid(row=1, column=0, sticky="w", padx=(0, 8), pady=5)
        modebox = ttk.Frame(opts)
        modebox.grid(row=1, column=1, sticky="w", pady=5)
        ttk.Radiobutton(modebox, text="One file", variable=self.mode, value="onefile").pack(side="left", padx=(0, 14))
        ttk.Radiobutton(modebox, text="One folder", variable=self.mode, value="onedir").pack(side="left")
        ttk.Checkbutton(opts, text="Show console window (useful for debugging)", variable=self.console).grid(row=2, column=0, columnspan=2, sticky="w", pady=3)
        ttk.Checkbutton(opts, text="Clean previous build files", variable=self.clean).grid(row=3, column=0, columnspan=2, sticky="w", pady=3)
        ttk.Checkbutton(opts, text="Use UPX if installed", variable=self.upx).grid(row=4, column=0, columnspan=2, sticky="w", pady=3)
        ttk.Checkbutton(opts, text="Collect optional media / plugin packages (larger build)", variable=self.collect_optional).grid(row=5, column=0, columnspan=2, sticky="w", pady=3)

        actions = ttk.Frame(self)
        actions.pack(fill="x", pady=(0, 8))
        self.build_btn = ttk.Button(actions, text="Build executable", command=self.start_build)
        self.build_btn.pack(side="left")
        ttk.Button(actions, text="Open output folder", command=self.open_output).pack(side="left", padx=8)
        ttk.Button(actions, text="Save build command", command=self.save_command).pack(side="left")

        self.progress = ttk.Progressbar(self, mode="indeterminate")
        self.progress.pack(fill="x", pady=(4, 8))
        ttk.Label(self, text="Build log").pack(anchor="w")
        self.log = tk.Text(self, height=18, wrap="word", font=("Consolas", 9), state="disabled")
        self.log.pack(fill="both", expand=True)
        self._log("Ready. Install dependencies from requirements.txt before building.")

    def _path_row(self, parent, label, variable, command):
        row = ttk.Frame(parent)
        row.pack(fill="x", pady=4)
        ttk.Label(row, text=label, width=20).pack(side="left")
        ttk.Entry(row, textvariable=variable).pack(side="left", fill="x", expand=True, padx=7)
        ttk.Button(row, text="Browse...", command=command).pack(side="left")

    def _pick_source(self):
        path = filedialog.askopenfilename(filetypes=[("Python files", "*.py"), ("All files", "*.*")])
        if path:
            self.source.set(path)

    def _pick_output(self):
        path = filedialog.askdirectory()
        if path:
            self.output.set(path)

    def _pick_python(self):
        path = filedialog.askopenfilename(filetypes=[("Python executable", "python.exe" if os.name == "nt" else "python"), ("All files", "*.*")])
        if path:
            self.python.set(path)

    def _make_command(self):
        source = Path(self.source.get()).expanduser()
        if not source.is_file():
            raise ValueError("Select a valid HariOKE Python source file.")
        if not self.name.get().strip():
            raise ValueError("Enter an executable name.")
        out = Path(self.output.get()).expanduser()
        out.mkdir(parents=True, exist_ok=True)

        cmd = [self.python.get(), "-m", "PyInstaller", "--noconfirm"]
        if self.clean.get():
            cmd.append("--clean")
        cmd += ["--name", self.name.get().strip(), "--distpath", str(out),
                "--workpath", str(out / "_pyinstaller_work"),
                "--specpath", str(out / "_pyinstaller_spec")]
        cmd.append("--onefile" if self.mode.get() == "onefile" else "--onedir")
        cmd.append("--console" if self.console.get() else "--windowed")
        if self.upx.get():
            cmd.append("--upx-dir")
            cmd.append(str(Path(self.python.get()).resolve().parent))
        # These are dynamically imported or loaded by the app.
        cmd += [
            "--hidden-import=mido.backends.rtmidi",
            "--hidden-import=PIL.ImageTk",
            "--hidden-import=PIL.ImageSequence",
            "--hidden-import=imageio_ffmpeg",
        ]
        if self.collect_optional.get():
            for package in OPTIONAL_PACKAGES:
                cmd += ["--collect-all", package]
        cmd.append(str(source.resolve()))
        return cmd, out

    def start_build(self):
        if self.worker and self.worker.is_alive():
            return
        try:
            cmd, out = self._make_command()
        except Exception as exc:
            messagebox.showerror("Cannot start build", str(exc))
            return
        self.build_btn.configure(state="disabled")
        self.progress.start(10)
        self._log("\n" + "=" * 72)
        self._log("COMMAND:\n" + subprocess.list2cmdline(cmd))
        self._log("Build started...")
        self.worker = threading.Thread(target=self._run_build, args=(cmd, out), daemon=True)
        self.worker.start()

    def _run_build(self, cmd, out):
        try:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, encoding="utf-8", errors="replace",
                                    cwd=str(Path(cmd[-1]).resolve().parent))
            for line in proc.stdout:
                self.events.put(("log", line.rstrip()))
            code = proc.wait()
            self.events.put(("done", (code, str(out))))
        except Exception as exc:
            self.events.put(("error", str(exc)))

    def _poll_events(self):
        try:
            while True:
                kind, payload = self.events.get_nowait()
                if kind == "log":
                    self._log(payload)
                elif kind == "done":
                    code, out = payload
                    self.progress.stop()
                    self.build_btn.configure(state="normal")
                    if code == 0:
                        self._log("\nBUILD SUCCEEDED. Output: " + out)
                        messagebox.showinfo("Build complete", f"PyInstaller finished successfully.\n\nOutput:\n{out}")
                    else:
                        self._log(f"\nBUILD FAILED (exit code {code}). Review the log above.")
                        messagebox.showerror("Build failed", f"PyInstaller exited with code {code}.")
                elif kind == "error":
                    self.progress.stop()
                    self.build_btn.configure(state="normal")
                    self._log("ERROR: " + payload)
                    messagebox.showerror("Build error", payload)
        except queue.Empty:
            pass
        self.after(100, self._poll_events)

    def _log(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", message + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def open_output(self):
        folder = Path(self.output.get()).expanduser()
        folder.mkdir(parents=True, exist_ok=True)
        if os.name == "nt":
            os.startfile(folder)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", str(folder)])
        else:
            subprocess.Popen(["xdg-open", str(folder)])

    def save_command(self):
        try:
            cmd, _ = self._make_command()
        except Exception as exc:
            messagebox.showerror("Invalid settings", str(exc))
            return
        from tkinter import filedialog
        path = filedialog.asksaveasfilename(defaultextension=".txt",
                                            initialfile="build-command.txt",
                                            filetypes=[("Text files", "*.txt")])
        if path:
            Path(path).write_text(subprocess.list2cmdline(cmd), encoding="utf-8")
            messagebox.showinfo("Saved", "Build command saved.")

if __name__ == "__main__":
    Builder().mainloop()
