import os
import tkinter as tk
from tkinter import filedialog, messagebox

# Default SteamVR location on most Windows installs
DEFAULT_STEAMVR_PATH = r"C:\Program Files (x86)\Steam\steamapps\common\SteamVR"


class SteamVRToggleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ethers No VR")
        self.root.geometry("620x330")
        self.root.resizable(False, False)
        self.root.configure(bg="#111827")

        self.steamvr_path = None
        self.disabled_path = None

        self.main_frame = tk.Frame(root, bg="#111827")
        self.main_frame.pack(fill="both", expand=True, padx=24, pady=22)

        self.title_label = tk.Label(
            self.main_frame,
            text="Ether's NoVR",
            font=("Segoe UI", 24, "bold"),
            fg="#F9FAFB",
            bg="#111827"
        )
        self.title_label.pack(pady=(4, 2))

        self.subtitle_label = tk.Label(
            self.main_frame,
            text="Quickly enable or disable SteamVR when games keep launching it for no reason.",
            font=("Segoe UI", 10),
            fg="#9CA3AF",
            bg="#111827"
        )
        self.subtitle_label.pack(pady=(0, 16))

        self.card_frame = tk.Frame(
            self.main_frame,
            bg="#1F2937",
            highlightbackground="#374151",
            highlightthickness=1
        )
        self.card_frame.pack(fill="x", padx=4, pady=4)

        self.status_label = tk.Label(
            self.card_frame,
            text="Checking SteamVR folder...",
            font=("Segoe UI", 13, "bold"),
            fg="#F9FAFB",
            bg="#1F2937"
        )
        self.status_label.pack(pady=(18, 6))

        self.path_label = tk.Label(
            self.card_frame,
            text="",
            font=("Segoe UI", 9),
            fg="#D1D5DB",
            bg="#1F2937",
            wraplength=540,
            justify="center"
        )
        self.path_label.pack(pady=(0, 12))

        self.toggle_button = tk.Button(
            self.card_frame,
            text="Loading...",
            font=("Segoe UI", 12, "bold"),
            width=24,
            height=2,
            command=self.toggle_steamvr,
            state="disabled",
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            cursor="hand2"
        )
        self.toggle_button.pack(pady=(4, 18))

        self.bottom_frame = tk.Frame(self.main_frame, bg="#111827")
        self.bottom_frame.pack(pady=14)

        self.manual_button = tk.Button(
            self.bottom_frame,
            text="Manually Locate SteamVR Folder",
            font=("Segoe UI", 10),
            command=self.manually_locate_folder,
            bg="#374151",
            fg="#F9FAFB",
            activebackground="#4B5563",
            activeforeground="#F9FAFB",
            relief="flat",
            padx=12,
            pady=7,
            cursor="hand2"
        )
        self.manual_button.grid(row=0, column=0, padx=6)

        self.refresh_button = tk.Button(
            self.bottom_frame,
            text="Refresh Status",
            font=("Segoe UI", 10),
            command=self.refresh_status,
            bg="#374151",
            fg="#F9FAFB",
            activebackground="#4B5563",
            activeforeground="#F9FAFB",
            relief="flat",
            padx=12,
            pady=7,
            cursor="hand2"
        )
        self.refresh_button.grid(row=0, column=1, padx=6)

        self.footer_label = tk.Label(
            self.main_frame,
            text="Tip: close Steam completely before switching if Windows blocks the rename.",
            font=("Segoe UI", 8),
            fg="#6B7280",
            bg="#111827"
        )
        self.footer_label.pack(pady=(4, 0))

        self.find_default_folder()

    def find_default_folder(self):
        """Check the default C drive SteamVR location first."""
        enabled_path = DEFAULT_STEAMVR_PATH
        disabled_path = DEFAULT_STEAMVR_PATH + "_"

        if os.path.isdir(enabled_path):
            self.set_paths(enabled_path)
        elif os.path.isdir(disabled_path):
            self.set_paths(enabled_path)
        else:
            self.steamvr_path = enabled_path
            self.disabled_path = disabled_path
            self.status_label.config(text="Could not locate SteamVR folder.", fg="#F87171")
            self.path_label.config(text="Expected location: " + enabled_path)
            self.toggle_button.config(text="SteamVR Not Found", state="disabled", bg="#4B5563")

    def set_paths(self, enabled_path):
        """Store the enabled and disabled versions of the SteamVR folder path."""
        if enabled_path.endswith("_"):
            enabled_path = enabled_path[:-1]

        self.steamvr_path = enabled_path
        self.disabled_path = enabled_path + "_"
        self.refresh_status()

    def get_status(self):
        """Return enabled, disabled, missing, or conflict."""
        enabled_exists = os.path.isdir(self.steamvr_path)
        disabled_exists = os.path.isdir(self.disabled_path)

        if enabled_exists and not disabled_exists:
            return "enabled"
        elif disabled_exists and not enabled_exists:
            return "disabled"
        elif enabled_exists and disabled_exists:
            return "conflict"
        else:
            return "missing"

    def refresh_status(self):
        """Update the UI based on whether SteamVR is enabled or disabled."""
        if not self.steamvr_path or not self.disabled_path:
            self.toggle_button.config(text="SteamVR Not Found", state="disabled", bg="#4B5563")
            return

        status = self.get_status()

        if status == "enabled":
            self.status_label.config(text="SteamVR is currently ENABLED", fg="#34D399")
            self.path_label.config(text="Located at: " + self.steamvr_path)
            self.toggle_button.config(
                text="Disable SteamVR",
                state="normal",
                bg="#DC2626",
                activebackground="#B91C1C"
            )

        elif status == "disabled":
            self.status_label.config(text="SteamVR is currently DISABLED", fg="#FBBF24")
            self.path_label.config(text="Located at: " + self.disabled_path)
            self.toggle_button.config(
                text="Enable SteamVR",
                state="normal",
                bg="#2563EB",
                activebackground="#1D4ED8"
            )

        elif status == "conflict":
            self.status_label.config(text="Problem: both SteamVR and SteamVR_ exist.", fg="#F87171")
            self.path_label.config(text="Delete or rename one of these folders manually first.")
            self.toggle_button.config(text="Fix Folder Conflict", state="disabled", bg="#4B5563")

        else:
            self.status_label.config(text="Could not locate SteamVR folder.", fg="#F87171")
            self.path_label.config(text="Expected location: " + self.steamvr_path)
            self.toggle_button.config(text="SteamVR Not Found", state="disabled", bg="#4B5563")

    def toggle_steamvr(self):
        """Rename SteamVR to SteamVR_ or SteamVR_ back to SteamVR."""
        status = self.get_status()

        try:
            if status == "enabled":
                os.rename(self.steamvr_path, self.disabled_path)
                messagebox.showinfo("SteamVR Disabled", "SteamVR folder renamed to SteamVR_")

            elif status == "disabled":
                os.rename(self.disabled_path, self.steamvr_path)
                messagebox.showinfo("SteamVR Enabled", "SteamVR_ folder renamed back to SteamVR")

            elif status == "conflict":
                messagebox.showerror(
                    "Folder Conflict",
                    "Both SteamVR and SteamVR_ exist. Fix that manually before using this tool."
                )

            else:
                messagebox.showerror(
                    "SteamVR Not Found",
                    "The SteamVR folder could not be found. Use the manual locate button."
                )

        except PermissionError:
            messagebox.showerror(
                "Permission Error",
                "Windows blocked the rename. Close Steam completely, then run this app as Administrator."
            )
        except OSError as error:
            messagebox.showerror("Rename Failed", f"Windows could not rename the folder:\n\n{error}")

        self.refresh_status()

    def manually_locate_folder(self):
        """Let the user pick either SteamVR or SteamVR_ manually."""
        selected_folder = filedialog.askdirectory(title="Select your SteamVR or SteamVR_ folder")

        if not selected_folder:
            return

        folder_name = os.path.basename(selected_folder)

        if folder_name not in ["SteamVR", "SteamVR_"]:
            messagebox.showerror(
                "Wrong Folder",
                "Please select the actual SteamVR folder or SteamVR_ folder, not the parent folder."
            )
            return

        self.set_paths(selected_folder)


if __name__ == "__main__":
    root = tk.Tk()
    app = SteamVRToggleApp(root)
    root.mainloop()
