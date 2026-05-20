import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import cv2
import time
from ultralytics import YOLO

class SmartTrafficDashboard:
    def __init__(self, window):
        self.window = window
        self.window.title("Smart Adaptive Traffic Management System - Control Panel")
        self.window.geometry("1400x820")
        self.window.configure(bg="#243345" )
        
        # --- MODEL & SIMULATION CONFIG ---
        self.model = YOLO("yolov8n.pt")
        self.VEHICLE_CLASSES = [2, 3, 5, 7]
        self.lane_videos = {
            "North": "north.mp4",
            "South": "south.mp4",
            "East": "east.mp4",
            "West": "west.mp4"
        }
        
        self.caps = {}
        for lane, video_file in self.lane_videos.items():
            self.caps[lane] = cv2.VideoCapture(video_file)

        # State Variables
        self.lanes_order = ["North", "South", "East", "West"]
        self.current_active_index = 0
        self.current_light_state = "GREEN"
        self.current_phase_duration = 0
        self.phase_start_time = time.time()
        self.is_first_frame = True
        
        self.is_running = False
        
        # Analytics Tracking
        self.vehicles_cleared_count = {lane: 0 for lane in self.lanes_order}
        
        # --- STYLING & THEMES ---
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure(".", background="#121212", foreground="#ffffff")
        self.style.configure("TLabel", background="#121212", foreground="#ffffff", font=("Helvetica", 11))
        self.style.configure("TButton", background="#1f1f1f", foreground="#ffffff", font=("Helvetica", 10, "bold"), borderwidth=1)
        self.style.map("TButton", background=[("active", "#333333")])
        
        # Build UI Elements
        self.build_ui()
        
    def build_ui(self):
        # Master Grid Layout
        self.window.columnconfigure(0, weight=1) # Controls column
        self.window.columnconfigure(1, weight=3) # Video Grid column
        self.window.rowconfigure(0, weight=1)
        
        # --- LEFT SIDEBAR PANEL (Controls & Stats) ---
        sidebar = tk.Frame(self.window, bg="#1e1e1e", width=380)
        sidebar.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        sidebar.grid_propagate(False)
        
        # Dashboard Title Header
        header = tk.Label(sidebar, text="Adaptive Controller Dashboard", font=("Helvetica", 16, "bold"), fg="#deff9a", bg="#1e1e1e")
        header.pack(pady=15, anchor="w", padx=15)
        
        # Control Buttons Frame
        btn_frame = tk.LabelFrame(sidebar, text="System Power", fg="#daffde", bg="#1e1e1e", font=("Helvetica", 11, "bold"), padx=10, pady=10)
        btn_frame.pack(fill="x", padx=15, pady=10)
        
        self.start_btn = tk.Button(btn_frame, text="▶ START SYSTEM", bg="#10b981", fg="white", font=("Helvetica", 11, "bold"), command=self.start_simulation)
        self.start_btn.pack(side="left", fill="x", expand=True, padx=5)
        
        self.stop_btn = tk.Button(btn_frame, text="⏸ PAUSE", bg="#ef4444", fg="white", font=("Helvetica", 11, "bold"), command=self.stop_simulation, state="disabled")
        self.stop_btn.pack(side="left", fill="x", expand=True, padx=5)
        
        # Stats / Performance Panel
        stats_frame = tk.LabelFrame(sidebar, text="Real-time Analytics", fg="#daffde", bg="#1e1e1e", font=("Helvetica", 11, "bold"), padx=10, pady=10)
        stats_frame.pack(fill="x", padx=15, pady=10)
        
        self.stat_labels = {}
        for lane in self.lanes_order:
            row_frame = tk.Frame(stats_frame, bg="#1e1e1e")
            row_frame.pack(fill="x", pady=4)
            lbl = tk.Label(row_frame, text=f"{lane} Lane Cleared:", fg="#ffffff", bg="#1e1e1e")
            lbl.pack(side="left")
            val = tk.Label(row_frame, text="0 cars", fg="#deff9a", bg="#1e1e1e", font=("Helvetica", 10, "bold"))
            val.pack(side="right")
            self.stat_labels[lane] = val
            
        # Logging Panel
        log_frame = tk.LabelFrame(sidebar, text="Live System Logs", fg="#daffde", bg="#1e1e1e", font=("Helvetica", 11, "bold"), padx=10, pady=10)
        log_frame.pack(fill="both", expand=True, padx=15, pady=10)
        
        self.log_widget = tk.Text(log_frame, bg="#121212", fg="#00ff00", font=("Consolas", 9), wrap="word", state="disabled")
        self.log_widget.pack(fill="both", expand=True)
        self.log_event("System Initialized. Ready to monitor lanes.")

        # --- RIGHT COLUMN PANEL (Video Monitor Layout Grid) ---
        self.video_panel = tk.Frame(self.window, bg="#121212")
        self.video_panel.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.video_panel.rowconfigure(0, weight=1)
        self.video_panel.columnconfigure(0, weight=1)
        
        # Display Placeholder / Active Screen inside Tkinter Label Canvas
        self.video_label = tk.Label(self.video_panel, bg="#000000")
        self.video_label.grid(row=0, column=0, sticky="nsew")
        self.show_placeholder()
        
    # --- HELPER LOGIC FUNCTIONS ---
    def log_event(self, message):
        self.log_widget.config(state="normal")
        timestamp = time.strftime("[%H:%M:%S]")
        self.log_widget.insert("end", f"{timestamp} {message}\n")
        self.log_widget.see("end")
        self.log_widget.config(state="disabled")

    def show_placeholder(self):
        # Creates an attractive dashboard empty state before system starts
        placeholder_img = Image.new("RGB", (960, 720), color="#1e1e1e")
        tk_img = ImageTk.PhotoImage(image=placeholder_img)
        self.video_label.imgtk = tk_img
        self.video_label.configure(image=tk_img)
        
    def calculate_green_time(self, count):
        if count <= 2: return 10
        elif 3 <= count <= 10: return 20
        elif 11 <= count <= 20: return 40
        else: return 60

    # --- SIMULATION STATE SYSTEM CONTROLS ---
    def start_simulation(self):
        if not self.is_running:
            self.is_running = True
            self.start_btn.config(state="disabled")
            self.stop_btn.config(state="normal")
            self.log_event("AI Tracking System Activated.")
            self.run_simulation_loop()
            
    def stop_simulation(self):
        self.is_running = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        self.log_event("AI Tracking System Paused.")

    # --- THE RUNNING UPDATE LOOP ---
    def run_simulation_loop(self):
        if not self.is_running:
            return

        current_counts = {}
        current_frames = {}
        all_success = True
        
        current_time = time.time()
        elapsed_time = current_time - self.phase_start_time
        
        # Identify currently green scheduled lane
        active_lane = self.lanes_order[self.current_active_index]

        # Read camera frames sequentially
        for lane, cap in self.caps.items():
            success, frame = cap.read()
            if not success:
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0) # loop standard files
                success, frame = cap.read()
                if not success:
                    all_success = False
                    break

            # Object analysis with YOLO model
            results = self.model(frame, verbose=False)
            
            count = 0
            for box in results[0].boxes:
                if int(box.cls[0]) in self.VEHICLE_CLASSES:
                    count += 1
            current_counts[lane] = count

            # Post-processed feedback overlay onto frames
            annotated_frame = results[0].plot()
            resized_frame = cv2.resize(annotated_frame, (480, 360))
            
            # Decide visual signal state representations
            if lane == active_lane:
                light_color = (0, 255, 0) if self.current_light_state == "GREEN" else (0, 255, 255)
                status_text = self.current_light_state
            else:
                light_color = (0, 0, 255)
                status_text = "RED"

            time_left = max(0, int(self.current_phase_duration - elapsed_time))

            # Cumulative Analytics Math updates
            if lane == active_lane and self.current_light_state == "GREEN":
                # Simulate vehicles clearing while green is lit
                if count > 0 and int(time_left) % 2 == 0:
                    self.vehicles_cleared_count[lane] += 1
                    self.stat_labels[lane].config(text=f"{self.vehicles_cleared_count[lane]} cars")

            # Paint status graphics onto the sub-panels
            cv2.circle(resized_frame, (30, 40), 15, light_color, -1)
            cv2.putText(resized_frame, f"{lane} Lane - {status_text}", (60, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.putText(resized_frame, f"Live Vehicles: {count}", (20, 95), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)
            
            if lane == active_lane:
                cv2.putText(resized_frame, f"Timer: {time_left}s", (20, 135), cv2.FONT_HERSHEY_SIMPLEX, 0.7, light_color, 2)
            else:
                cv2.putText(resized_frame, "Waiting...", (20, 135), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

            current_frames[lane] = resized_frame

        if not all_success:
            self.log_event("ERROR: One or more video streams failed to open.")
            self.stop_simulation()
            return

        # --- TIMER ENGINE STATE ENGINE SWITCHES ---
        if self.is_first_frame:
            self.current_phase_duration = self.calculate_green_time(current_counts[active_lane])
            self.is_first_frame = False

        # Check if current segment time elapsed
        if elapsed_time >= self.current_phase_duration:
            if self.current_light_state == "GREEN":
                self.current_light_state = "YELLOW"
                self.current_phase_duration = 3
                self.phase_start_time = time.time()
                self.log_event(f"Transition warning: {active_lane} lane switched to YELLOW.")
            else:
                # Switch Active Lane
                self.current_light_state = "GREEN"
                self.current_active_index = (self.current_active_index + 1) % 4
                next_lane = self.lanes_order[self.current_active_index]
                
                self.current_phase_duration = self.calculate_green_time(current_counts[next_lane])
                self.phase_start_time = time.time()
                self.log_event(f"AI Scheduled Switch: {next_lane} given {self.current_phase_duration}s Green light ({current_counts[next_lane]} cars detected).")

        # Stitched grid combination assembly (2x2 layout)
        top_row = cv2.hconcat([current_frames["North"], current_frames["South"]])
        bottom_row = cv2.hconcat([current_frames["East"], current_frames["West"]])
        grid_display = cv2.vconcat([top_row, bottom_row])

        # Convert layout frame format to Tkinter visual system compatibility
        rgb_frame = cv2.cvtColor(grid_display, cv2.COLOR_BGR2RGB)
        pil_img = Image.fromarray(rgb_frame)
        tk_img = ImageTk.PhotoImage(image=pil_img)
        
        self.video_label.imgtk = tk_img
        self.video_label.configure(image=tk_img)

        # Loop processing dynamically after ~10 milliseconds
        self.window.after(10, self.run_simulation_loop)

# Program Entry Point
if __name__ == "__main__":
    root = tk.Tk()
    app = SmartTrafficDashboard(root)
    
    # Safely close open captures on window exit
    def on_closing():
        app.is_running = False
        for cap in app.caps.values():
            cap.release()
        root.destroy()
        
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()