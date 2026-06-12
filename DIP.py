import tkinter as tk
from tkinter import filedialog, ttk
import numpy as np
from PIL import Image, ImageTk, ImageDraw
import cv2
from scipy.ndimage import gaussian_filter
import threading
import time
import os
import json
from collections import deque

import torch
import torchvision.transforms as T
from torchvision.models.segmentation import deeplabv3_mobilenet_v3_large
import tkinter as tk
from tkinter import Toplevel, Label

class AdvancedQuantumColorizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Quantum Chromatic Alchemist - Advanced Pseudo-Coloring Suite")
        self.root.geometry("1800x1200")
        self.root.configure(bg='#0a0a0a')
        
        # Modern color schemes
        self.color_palettes = {
            'Quantum Plasma': ['#ff0080', '#00ff80', '#8000ff'],
            'Neural Fire': ['#ff6b35', '#f7c59f', '#2a9d8f'],
            'Cyber Void': ['#00ffff', '#ff00ff', '#ffff00'],
            'Bio Luminescent': ['#39ff14', '#ff073a', '#0080ff'],
            'Cosmic Dust': ['#833ab4', '#fd1d1d', '#fcb045'],
            'Deep Ocean': ['#0077be', '#00a8e8', '#90e0ef'],
            'Volcanic': ['#ff0000', '#ff9500', '#ffcc00'],
            'Arctic Aurora': ['#00ff87', '#60efff', '#0061ff']
        }

        self.original_image = None
        self.processed_image = None
        self.animation_running = False
        self.animation_thread = None
        self.time_offset = 0
        self.current_palette = 'Quantum Plasma'
        self.algorithm_mode = 'frequency'
        
        # NEW: History system for undo/redo
        self.history = deque(maxlen=10)
        self.history_pointer = -1
        
        # NEW: GPU detection
        self.use_gpu = torch.cuda.is_available()
        if self.use_gpu:
            print(f"GPU Acceleration Enabled: {torch.cuda.get_device_name(0)}")
        
        # NEW: Animation particles for background
        self.particles = []
        self.init_particles(50)
        
        # NEW: Color transition state
        self.transition_active = False
        self.transition_progress = 0
        self.transition_from = None
        self.transition_to = None
        
        # NEW: Quantum entanglement parameters
        self.entanglement_strength = 0.7
        self.quantum_correlation_map = None
        self.entanglement_points = []
        
        self.color_palettes = {
            'Quantum Plasma': ['#ff0080', '#00ff80', '#8000ff'],
            'Neural Fire': ['#ff6b35', '#f7c59f', '#2a9d8f'],
            'Cyber Void': ['#00ffff', '#ff00ff', '#ffff00'],
            'Bio Luminescent': ['#39ff14', '#ff073a', '#0080ff'],
            'Cosmic Dust': ['#833ab4', '#fd1d1d', '#fcb045'],
            'Deep Ocean': ['#0077be', '#00a8e8', '#90e0ef'],
            'Volcanic': ['#ff0000', '#ff9500', '#ffcc00'],
            'Arctic Aurora': ['#00ff87', '#60efff', '#0061ff']
        }

        # --- Add default region palettes for semantic coloring ---
        self.default_region_palettes = {
            'sky': self.color_palettes['Quantum Plasma'],
            'water': self.color_palettes['Deep Ocean'],
            'tree': self.color_palettes['Bio Luminescent'],
            'ground': self.color_palettes['Volcanic'],
            'person': self.color_palettes['Quantum Plasma']
        }

        self.semantic_region_palettes = self.default_region_palettes.copy()

        # Map color palette buttons to target region
        self.palette_to_region = {
            'Quantum Plasma': 'sky',
            'Deep Ocean': 'water',
            'Bio Luminescent': 'tree',
            'Volcanic': 'ground',
            'Neural Fire': 'sky',
            'Cyber Void': 'sky',
            'Cosmic Dust': 'ground',
            'Arctic Aurora': 'water'
        }

        self.active_region = None

        self.device = "cuda" if self.use_gpu else "cpu"
        self.seg_model = deeplabv3_mobilenet_v3_large(weights="DEFAULT").to(self.device)
        self.seg_model.eval()

        # Transform for segmentation model input
        self.seg_transform = T.Compose([
            T.ToTensor(),
            T.Normalize(mean=[0.485, 0.456, 0.406],
                        std=[0.229, 0.224, 0.225])
        ])

        self.setup_advanced_ui()
        
        # NEW: Start background animation
        self.animate_background()
        
    def init_particles(self, count):
        """Initialize floating particles for background animation"""
        for _ in range(count):
            self.particles.append({
                'x': np.random.uniform(0, 1800),
                'y': np.random.uniform(0, 1200),
                'size': np.random.uniform(1, 3),
                'speed': np.random.uniform(0.2, 1.0),
                'color': np.random.choice(['#ff0080', '#00ff80', '#8000ff', '#00ffff', '#ff00ff']),
                'direction': np.random.uniform(0, 2 * np.pi)
            })
    
    def animate_background(self):
        """Animate background particles"""
        if hasattr(self, 'canvas'):
            self.canvas.delete("particles")
            
            for particle in self.particles:
                # Move particle
                particle['x'] += np.cos(particle['direction']) * particle['speed']
                particle['y'] += np.sin(particle['direction']) * particle['speed']
                
                # Bounce off edges
                if particle['x'] <= 0 or particle['x'] >= 1800:
                    particle['direction'] = np.pi - particle['direction']
                if particle['y'] <= 0 or particle['y'] >= 1200:
                    particle['direction'] = -particle['direction']
                
                # Draw particle
                x, y = int(particle['x']), int(particle['y'])
                size = int(particle['size'])
                self.canvas.create_oval(x-size, y-size, x+size, y+size, 
                                      fill=particle['color'], outline="", tags="particles")
        
        # Continue animation
        self.root.after(50, self.animate_background)
        
    def setup_advanced_ui(self):
        # NEW: Create canvas for animated background
        self.canvas = tk.Canvas(self.root, bg='#0a0a0a', highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Main container with modern layout
        main_container = tk.Frame(self.canvas, bg='#0a0a0a')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Header with animated title
        header_frame = tk.Frame(main_container, bg='#0a0a0a')
        header_frame.pack(fill=tk.X, pady=(0, 20))

        self.title_label = tk.Label(header_frame, 
            text="⚡ QUANTUM CHROMATIC ALCHEMIST ⚡",
            font=('Arial', 28, 'bold'), 
            bg='#0a0a0a', 
            fg=self.color_palettes['Quantum Plasma'][0])
        self.title_label.pack()

        subtitle = tk.Label(header_frame,
            text="Advanced Pseudo-Coloring & Frequency Domain Manipulation",
            font=('Arial', 14),
            bg='#0a0a0a',
            fg='#888')
        subtitle.pack(pady=5)

        # NEW: GPU status indicator
        gpu_status = "✅ GPU ACCELERATED" if self.use_gpu else "⏹️ CPU MODE"
        gpu_label = tk.Label(header_frame,
            text=gpu_status,
            font=('Arial', 10, 'bold'),
            bg='#0a0a0a',
            fg='#00ff00' if self.use_gpu else '#ff4444')
        gpu_label.pack(pady=2)

        # Split panes
        panes_frame = tk.Frame(main_container, bg='#0a0a0a')
        panes_frame.pack(fill=tk.BOTH, expand=True)

        # Left pane - Controls with scroll
        control_outer = tk.Frame(panes_frame, bg='#1a1a1a', bd=2, relief=tk.RAISED)
        control_outer.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

        canvas = tk.Canvas(control_outer, bg='#1a1a1a', highlightthickness=0)
        scrollbar = ttk.Scrollbar(control_outer, orient="vertical", command=canvas.yview)
        self.control_pane = tk.Frame(canvas, bg='#1a1a1a')

        self.control_pane.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.control_pane, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.Y, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Right pane - Display
        display_pane = tk.Frame(panes_frame, bg='#0a0a0a')
        display_pane.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.setup_control_panel(self.control_pane)
        self.setup_display_panel(display_pane)
        
    def create_color_swatch(self, parent, palette_name, size=(80, 20)):
        """Create a visual color swatch for palette preview"""
        swatch_frame = tk.Frame(parent, bg='#1a1a1a')
        
        # Create mini color bars
        colors = self.color_palettes[palette_name]
        color_frame = tk.Frame(swatch_frame, bg='#1a1a1a', height=size[1], width=size[0])
        color_frame.pack_propagate(False)
        color_frame.pack(pady=2)
        
        # Calculate bar widths
        total_width = size[0]
        bar_width = total_width // len(colors)
        
        # Draw color bars
        for i, color in enumerate(colors):
            x1 = i * bar_width
            x2 = (i + 1) * bar_width if i < len(colors) - 1 else total_width
            tk.Frame(color_frame, bg=color, width=x2-x1).place(x=x1, y=0, height=size[1], width=x2-x1)
        
        return swatch_frame
        
    def setup_control_panel(self, parent):
        # File operations
        file_frame = tk.LabelFrame(parent, text="📁 FILE OPERATIONS", 
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a1a', fg='white', bd=2)
        file_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(file_frame, text="🖼️ Load Image", command=self.load_image,
                 font=('Arial', 11), bg='#4CAF50', fg='white',
                 padx=15, pady=8).pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(file_frame, text="💾 Save Results", command=self.save_results,
                 font=('Arial', 11), bg='#2196F3', fg='white',
                 padx=15, pady=8).pack(fill=tk.X, padx=5, pady=5)
        
        # NEW: Batch processing button
        tk.Button(file_frame, text="📚 Batch Process", command=self.batch_process,
                 font=('Arial', 11), bg='#9C27B0', fg='white',
                 padx=15, pady=8).pack(fill=tk.X, padx=5, pady=5)
        
        # NEW: History controls
        history_frame = tk.LabelFrame(parent, text="🕒 EDIT HISTORY", 
                                    font=('Arial', 12, 'bold'),
                                    bg='#1a1a1a', fg='white', bd=2)
        history_frame.pack(fill=tk.X, padx=10, pady=10)
        
        history_btn_frame = tk.Frame(history_frame, bg='#1a1a1a')
        history_btn_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(history_btn_frame, text="⏪ Undo", command=self.undo_edit,
                 font=('Arial', 10), bg='#FF9800', fg='white',
                 padx=10, pady=5).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)
        
        tk.Button(history_btn_frame, text="⏩ Redo", command=self.redo_edit,
                 font=('Arial', 10), bg='#FF9800', fg='white',
                 padx=10, pady=5).pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=2)
        
        # Algorithm selection
        algo_frame = tk.LabelFrame(parent, text="🔬 COLORING ALGORITHMS", 
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a1a', fg='white', bd=2)
        algo_frame.pack(fill=tk.X, padx=10, pady=10)
        
        algorithms = [
            ("Frequency Domain", "frequency"),
            ("Wave Interference", "wave"),
            ("Fractal Noise", "fractal"),
            ("Edge-Aware", "edge"),
            ("Histogram Matching", "histogram"),
            ("Neural Style", "neural"),
            ("Semantic Coloring", "semantic"),
            ("Quantum Wavefunction", "quantum"),
            ("Quantum Entanglement", "quantum_entanglement")  # NEW: Quantum Entanglement algorithm
        ]
        
        self.algo_var = tk.StringVar(value="frequency")
        for text, mode in algorithms:
            tk.Radiobutton(algo_frame, text=text, variable=self.algo_var,
                          value=mode, command=self.algorithm_changed,
                          font=('Arial', 10), bg='#1a1a1a', fg='white',
                          selectcolor='#333').pack(anchor=tk.W, padx=10, pady=2)
        
        # NEW: Quantum entanglement controls
        quantum_frame = tk.LabelFrame(parent, text="🔮 QUANTUM ENTANGLEMENT", 
                                    font=('Arial', 12, 'bold'),
                                    bg='#1a1a1a', fg='white', bd=2)
        quantum_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Entanglement strength
        tk.Label(quantum_frame, text="Entanglement Strength:", 
                font=('Arial', 10), bg='#1a1a1a', fg='white').pack(anchor=tk.W, padx=10, pady=(10,0))
        self.entanglement_scale = tk.Scale(quantum_frame, from_=0.1, to=1.0, resolution=0.1,
                                         orient=tk.HORIZONTAL, length=180,
                                         bg='#1a1a1a', fg='white', troughcolor='#333',
                                         command=lambda x: self.process_image())
        self.entanglement_scale.set(0.7)
        self.entanglement_scale.pack(fill=tk.X, padx=10, pady=(0,5))
        
        # Entanglement points control
        tk.Button(quantum_frame, text="🎯 Add Entanglement Point", 
                 command=self.add_entanglement_point,
                 font=('Arial', 10), bg='#9C27B0', fg='white').pack(fill=tk.X, padx=5, pady=2)
        
        tk.Button(quantum_frame, text="🔄 Clear Entanglement Points", 
                 command=self.clear_entanglement_points,
                 font=('Arial', 10), bg='#F44336', fg='white').pack(fill=tk.X, padx=5, pady=2)
        
        # Color palette selection
        palette_frame = tk.LabelFrame(parent, text="🎨 COLOR PALETTES", 
                                    font=('Arial', 12, 'bold'),
                                    bg='#1a1a1a', fg='white', bd=2)
        palette_frame.pack(fill=tk.X, padx=10, pady=10)
        
        palette_container = tk.Frame(palette_frame, bg='#1a1a1a')
        palette_container.pack(fill=tk.X, padx=5, pady=5)
        
        row, col = 0, 0
        for palette_name in self.color_palettes.keys():
            # Create button with color swatch
            btn_frame = tk.Frame(palette_container, bg='#1a1a1a')
            btn_frame.grid(row=row, column=col, padx=3, pady=3, sticky='ew')
            
            # Add color swatch preview
            swatch = self.create_color_swatch(btn_frame, palette_name)
            swatch.pack(fill=tk.X)
            
            btn = tk.Button(btn_frame, text=palette_name,
                          command=lambda p=palette_name: self.palette_changed(p),
                          font=('Arial', 9), bg='#333', fg='white',
                          padx=8, pady=4)
            btn.pack(fill=tk.X)
            
            col += 1
            if col > 1:
                col = 0
                row += 1
        
        palette_container.grid_columnconfigure(0, weight=1)
        palette_container.grid_columnconfigure(1, weight=1)
        
        # Advanced parameters
        param_frame = tk.LabelFrame(parent, text="⚙️ ADVANCED PARAMETERS", 
                                  font=('Arial', 12, 'bold'),
                                  bg='#1a1a1a', fg='white', bd=2)
        param_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Frequency scale
        tk.Label(param_frame, text="Frequency Scale:", 
                font=('Arial', 10), bg='#1a1a1a', fg='white').pack(anchor=tk.W, padx=10, pady=(10,0))
        self.freq_scale = tk.Scale(param_frame, from_=0.1, to=5.0, resolution=0.1,
                               orient=tk.HORIZONTAL, length=180,
                               bg='#1a1a1a', fg='white', troughcolor='#333',
                               command=lambda x: self.process_image())
        self.freq_scale.set(1.0)
        self.freq_scale.pack(fill=tk.X, padx=10, pady=(0,10))
        
        # Contrast enhancement
        tk.Label(param_frame, text="Contrast Boost:", 
                font=('Arial', 10), bg='#1a1a1a', fg='white').pack(anchor=tk.W, padx=10, pady=(10,0))
        self.contrast_scale = tk.Scale(param_frame, from_=1.0, to=3.0, resolution=0.1,
                                   orient=tk.HORIZONTAL, length=180,
                                   bg='#1a1a1a', fg='white', troughcolor='#333',
                                   command=lambda x: self.process_image())
        self.contrast_scale.set(1.5)
        self.contrast_scale.pack(fill=tk.X, padx=10, pady=(0,10))
        
        # NEW: Quantum parameters
        tk.Label(param_frame, text="Quantum Energy Level:", 
                font=('Arial', 10), bg='#1a1a1a', fg='white').pack(anchor=tk.W, padx=10, pady=(10,0))
        self.quantum_scale = tk.Scale(param_frame, from_=1, to=10, resolution=1,
                                   orient=tk.HORIZONTAL, length=180,
                                   bg='#1a1a1a', fg='white', troughcolor='#333',
                                   command=lambda x: self.process_image())
        self.quantum_scale.set(3)
        self.quantum_scale.pack(fill=tk.X, padx=10, pady=(0,10))
        
        # Animation controls
        anim_frame = tk.LabelFrame(parent, text="🎬 ANIMATION CONTROLS", 
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a1a', fg='white', bd=2)
        anim_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(anim_frame, text="▶️ Start Animation", command=self.start_animation,
                 font=('Arial', 11), bg='#00C853', fg='white',
                 padx=15, pady=8).pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(anim_frame, text="⏹️ Stop Animation", command=self.stop_animation,
                 font=('Arial', 11), bg='#FF5252', fg='white',
                 padx=15, pady=8).pack(fill=tk.X, padx=5, pady=5)
        
        # NEW: Export animation button
        tk.Button(anim_frame, text="📹 Export Animation", command=self.export_animation,
                 font=('Arial', 11), bg='#E91E63', fg='white',
                 padx=15, pady=8).pack(fill=tk.X, padx=5, pady=5)
        
        # Animation speed
        tk.Label(anim_frame, text="Animation Speed:", 
                font=('Arial', 10), bg='#1a1a1a', fg='white').pack(anchor=tk.W, padx=10, pady=(10,0))
        self.speed_scale = tk.Scale(anim_frame, from_=1, to=10,
                               orient=tk.HORIZONTAL, length=180,
                               bg='#1a1a1a', fg='white', troughcolor='#333')
        self.speed_scale.set(5)
        self.speed_scale.pack(fill=tk.X, padx=10, pady=(0,10))
        
    def add_entanglement_point(self):
        """Allow user to click on image to add entanglement points"""
        if self.original_image is None:
            self.status_label.config(text="Please load an image first!")
            return
            
        self.status_label.config(text="Click on the original image to add quantum entanglement points")
        self.original_label.bind("<Button-1>", self._on_image_click)
        
    def _on_image_click(self, event):
        """Handle clicks on the original image to add entanglement points"""
        if self.original_image is None:
            return
            
        # Get click coordinates relative to displayed image
        img_x = event.x
        img_y = event.y
        
        # Store the entanglement point
        self.entanglement_points.append((img_x, img_y))
        self.status_label.config(text=f"Entanglement point added at ({img_x}, {img_y}). Total: {len(self.entanglement_points)}")
        
        # Reprocess image with new entanglement point
        self.process_image()
        
    def clear_entanglement_points(self):
        """Clear all entanglement points"""
        self.entanglement_points = []
        self.status_label.config(text="All entanglement points cleared")
        self.process_image()
        
    def setup_display_panel(self, parent):
        # Results display area
        display_frame = tk.Frame(parent, bg='#0a0a0a')
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        # Original image
        orig_frame = tk.LabelFrame(display_frame, text="ORIGINAL IMAGE", 
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a1a', fg='white', bd=2)
        orig_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.original_label = tk.Label(orig_frame, bg='#000000', 
                                     text="No image loaded", 
                                     font=('Arial', 14), fg='#666')
        self.original_label.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Processed image
        proc_frame = tk.LabelFrame(display_frame, text="PSEUDO-COLORED RESULT", 
                                 font=('Arial', 12, 'bold'),
                                 bg='#1a1a1a', fg='white', bd=2)
        proc_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        self.processed_label = tk.Label(proc_frame, bg='#000000',
                                      text="Processed image will appear here",
                                      font=('Arial', 14), fg='#666')
        self.processed_label.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.original_label.bind("<Motion>", self.update_color_picker)
        self.original_label.bind("<Leave>", self.hide_color_picker)
        self.original_label.bind("<Button-1>", self.pick_color)

        self.processed_label.bind("<Motion>", self.update_color_picker)
        self.processed_label.bind("<Leave>", self.hide_color_picker)
        self.processed_label.bind("<Button-1>", self.pick_color)
        
        # Status bar
        self.status_frame = tk.Frame(parent, bg='#1a1a1a', height=30)
        self.status_frame.pack(fill=tk.X, pady=(10, 0))
        self.status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(self.status_frame,
                                   text="Ready to transform your images...",
                                   font=('Arial', 11), bg='#1a1a1a', fg='#FFD700')
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        self.progress = ttk.Progressbar(self.status_frame, mode='indeterminate')
        self.progress.pack(side=tk.RIGHT, padx=10, pady=5)
        
    # NEW: History management methods
    def save_to_history(self):
        """Save current state to history"""
        if self.processed_image is not None:
            # Convert to serializable format
            history_item = {
                'image': self.processed_image.copy(),
                'palette': self.current_palette,
                'algorithm': self.algo_var.get(),
                'timestamp': time.time()
            }
            
            # If we're in the middle of history, truncate future history
            if self.history_pointer < len(self.history) - 1:
                self.history = deque(list(self.history)[:self.history_pointer + 1], maxlen=10)
            
            self.history.append(history_item)
            self.history_pointer = len(self.history) - 1
    
    def undo_edit(self):
        """Revert to previous state"""
        if self.history_pointer > 0:
            self.history_pointer -= 1
            self.restore_from_history()
    
    def redo_edit(self):
        """Restore next state"""
        if self.history_pointer < len(self.history) - 1:
            self.history_pointer += 1
            self.restore_from_history()
    
    def restore_from_history(self):
        """Restore state from history"""
        if 0 <= self.history_pointer < len(self.history):
            history_item = self.history[self.history_pointer]
            self.processed_image = history_item['image']
            self.current_palette = history_item['palette']
            self.algo_var.set(history_item['algorithm'])
            self.update_processed_display()
            self.status_label.config(text=f"Restored state from {time.strftime('%H:%M:%S', time.localtime(history_item['timestamp']))}")
    
    # NEW: Batch processing method
    def batch_process(self):
        """Process multiple images at once"""
        files = filedialog.askopenfilenames(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff *.webp")])
        
        if files:
            self.progress.start()
            self.status_label.config(text=f"Batch processing {len(files)} images...")
            
            output_dir = filedialog.askdirectory(title="Select output directory")
            if output_dir:
                threading.Thread(target=self._batch_process_thread, args=(files, output_dir), daemon=True).start()
    
    def _batch_process_thread(self, files, output_dir):
        """Thread for batch processing"""
        try:
            for i, file_path in enumerate(files):
                # Load and process each image
                img = cv2.imread(file_path)
                if img is not None:
                    if len(img.shape) == 3:
                        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    else:
                        gray = img
                    
                    self.original_image = gray
                    result = self.process_image(return_result=True)
                    
                    # Save result
                    filename = os.path.basename(file_path)
                    name, ext = os.path.splitext(filename)
                    output_path = os.path.join(output_dir, f"{name}_colored{ext}")
                    
                    save_image = cv2.cvtColor(result, cv2.COLOR_RGB2BGR)
                    cv2.imwrite(output_path, save_image)
                    
                    # Update progress
                    progress = (i + 1) / len(files) * 100
                    self.root.after(0, lambda: self.status_label.config(
                        text=f"Batch progress: {i+1}/{len(files)} ({progress:.1f}%)"))
            
            self.root.after(0, lambda: self.status_label.config(text=f"Batch processing complete! Saved to {output_dir}"))
            
        except Exception as e:
            self.root.after(0, lambda: self.status_label.config(text=f"Batch processing error: {str(e)}"))
        finally:
            self.root.after(0, self.progress.stop)
    
    # NEW: Animation export method
    def export_animation(self):
        """Export current animation as GIF or video"""
        if self.original_image is None:
            self.status_label.config(text="Please load an image first!")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".gif",
            filetypes=[("GIF files", "*.gif"), ("MP4 files", "*.mp4"), ("All files", "*.*")])
        
        if filename:
            self.status_label.config(text="Rendering animation...")
            threading.Thread(target=self._render_animation, args=(filename,), daemon=True).start()
    
    def _render_animation(self, filename):
        """Render animation to file"""
        try:
            frames = []
            duration = 5  # seconds
            fps = 10
            total_frames = duration * fps
            
            original_time_offset = self.time_offset
            
            for frame in range(total_frames):
                self.time_offset = original_time_offset + (frame / total_frames) * 4 * np.pi
                result = self.process_image(return_result=True)
                frames.append(result)
                
                # Update progress
                progress = (frame + 1) / total_frames * 100
                self.root.after(0, lambda: self.status_label.config(
                    text=f"Rendering animation: {progress:.1f}%"))
            
            # Reset time offset
            self.time_offset = original_time_offset
            
            # Save as GIF or video
            if filename.lower().endswith('.gif'):
                # Convert frames to PIL Images and save as GIF
                pil_frames = []
                for frame in frames:
                    pil_frame = Image.fromarray(frame)
                    pil_frames.append(pil_frame)
                
                pil_frames[0].save(filename, save_all=True, append_images=pil_frames[1:], 
                                 duration=1000//fps, loop=0)
            else:
                # Save as video
                height, width = frames[0].shape[:2]
                fourcc = cv2.VideoWriter_fourcc(*'mp4v')
                out = cv2.VideoWriter(filename, fourcc, fps, (width, height))
                
                for frame in frames:
                    video_frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                    out.write(video_frame)
                
                out.release()
            
            self.root.after(0, lambda: self.status_label.config(text=f"Animation saved as {os.path.basename(filename)}"))
            
        except Exception as e:
            self.root.after(0, lambda: self.status_label.config(text=f"Animation export error: {str(e)}"))
    
    # NEW: Quantum Entanglement coloring algorithm
    def quantum_entanglement_coloring(self):
        """Quantum entanglement-inspired coloring using correlation matrices"""
        gray = self.original_image
        if gray is None:
            return None
            
        h, w = gray.shape
        normalized = gray.astype(float) / 255.0
        
        # Create quantum correlation matrix
        correlation_map = self._create_quantum_correlation_map(h, w)
        
        # Apply entanglement effects
        entangled_image = self._apply_quantum_entanglement(normalized, correlation_map)
        
        # Color mapping with quantum interference
        palette = self.color_palettes[self.current_palette]
        
        # Quantum superposition of color states
        r = entangled_image * self.hex_to_rgb(palette[0])[0] / 255.0
        g = entangled_image * self.hex_to_rgb(palette[1])[1] / 255.0
        b = entangled_image * self.hex_to_rgb(palette[2])[2] / 255.0
        
        # Add quantum phase interference
        phase_shift = np.sin(self.time_offset * 3 + correlation_map * 5) * 0.3
        r = np.clip(r + phase_shift, 0, 1)
        g = np.clip(g + phase_shift * 1.2, 0, 1)
        b = np.clip(b + phase_shift * 0.8, 0, 1)
        
        colored = np.stack([r, g, b], axis=2)
        colored = np.clip(colored * 255 * self.contrast_scale.get(), 0, 255).astype(np.uint8)
        
        return colored
    
    def _create_quantum_correlation_map(self, h, w):
        """Create quantum correlation matrix simulating entanglement"""
        # Start with random quantum states
        correlation_map = np.random.randn(h, w) * 0.1
        
        # Add user-defined entanglement points
        if self.entanglement_points and self.original_image is not None:
            display_h, display_w = self.original_label.winfo_height(), self.original_label.winfo_width()
            img_h, img_w = self.original_image.shape
            
            for point_x, point_y in self.entanglement_points:
                # Convert display coordinates to image coordinates
                img_x = int((point_x / display_w) * img_w)
                img_y = int((point_y / display_h) * img_h)
                
                # Create quantum correlation wave from this point
                y, x = np.ogrid[:h, :w]
                distance = np.sqrt((x - img_x)**2 + (y - img_y)**2)
                
                # Quantum wavefunction spreading
                wave = np.exp(-distance / (50 * self.entanglement_scale.get()))
                wave *= np.sin(distance * 0.1 + self.time_offset * 2)
                
                correlation_map += wave * self.entanglement_scale.get()
        
        # Add global quantum fluctuations
        global_fluctuations = np.random.randn(h, w) * 0.05
        correlation_map += global_fluctuations
        
        # Normalize correlation map
        correlation_map = (correlation_map - correlation_map.min()) / (correlation_map.max() - correlation_map.min())
        
        return correlation_map
    
    def _apply_quantum_entanglement(self, image, correlation_map):
        """Apply quantum entanglement effects to the image"""
        strength = self.entanglement_scale.get()
        
        # Quantum non-local effects (pixels influence distant pixels)
        entangled = image.copy()
        
        # Apply correlation-based transformations
        for i in range(3):  # Multiple passes for stronger entanglement
            # Quantum Fourier transform-like operation
            fft = np.fft.fft2(entangled)
            fft_shift = np.fft.fftshift(fft)
            
            # Modify frequencies based on quantum correlations
            fft_shift *= (1 + correlation_map * strength * 0.5)
            
            # Inverse transform
            fft_ishift = np.fft.ifftshift(fft_shift)
            entangled = np.real(np.fft.ifft2(fft_ishift))
            
            # Add quantum measurement effects
            measurement_noise = np.random.randn(*entangled.shape) * 0.02 * strength
            entangled += measurement_noise
        
        # Ensure values stay in valid range
        entangled = np.clip(entangled, 0, 1)
        
        return entangled

    # NEW: Quantum-inspired coloring algorithm
    def quantum_wavefunction_coloring(self):
        """Quantum physics-inspired coloring using harmonic oscillator wavefunctions"""
        gray = self.original_image
        h, w = gray.shape
        normalized = gray.astype(float) / 255.0
        
        # Quantum parameters
        n = self.quantum_scale.get()  # Energy level
        hbar = 1.0  # Reduced Planck's constant
        m = 1.0     # Mass
        omega = 0.1 * self.freq_scale.get()  # Angular frequency
        
        y_coords, x_coords = np.meshgrid(np.linspace(-1, 1, h), np.linspace(-1, 1, w), indexing='ij')
        r = np.sqrt(x_coords**2 + y_coords**2)
        
        # Quantum harmonic oscillator wavefunction
        # ψ_n(x) = (1/√(2^n n!)) * (mω/πħ)^(1/4) * H_n(√(mω/ħ) x) * exp(-mωx²/2ħ)
        
        # For simplicity, we'll use approximate forms
        if n == 1:
            wavefunction = np.exp(-r**2 / (2 * 0.3**2))
        elif n == 2:
            wavefunction = r * np.exp(-r**2 / (2 * 0.4**2))
        else:
            wavefunction = (r**min(n-1, 3)) * np.exp(-r**2 / (2 * (0.2 + 0.1*n)**2))
        
        # Add time evolution: ψ(x,t) = ψ(x) * exp(-iE_n t/ħ)
        time_evolution = np.exp(1j * (n + 0.5) * self.time_offset)
        complex_wave = wavefunction * time_evolution
        
        # Probability density |ψ|²
        probability = np.abs(complex_wave)**2
        
        # Use different aspects of the wavefunction for color channels
        palette = self.color_palettes[self.current_palette]
        
        r_channel = normalized * (0.3 + 0.7 * probability) * self.hex_to_rgb(palette[0])[0] / 255.0
        g_channel = normalized * (0.3 + 0.7 * np.abs(complex_wave.real)) * self.hex_to_rgb(palette[1])[1] / 255.0
        b_channel = normalized * (0.3 + 0.7 * np.abs(complex_wave.imag)) * self.hex_to_rgb(palette[2])[2] / 255.0
        
        colored = np.stack([r_channel, g_channel, b_channel], axis=2)
        colored = np.clip(colored * 255 * self.contrast_scale.get(), 0, 255).astype(np.uint8)
        
        return colored

    def load_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff *.webp")])
        
        if file_path:
            self.progress.start()
            self.status_label.config(text="Loading and processing image...")
            
            # Load in thread to prevent UI freeze
            threading.Thread(target=self._load_image_thread, args=(file_path,), daemon=True).start()
    
    def _load_image_thread(self, file_path):
        try:
            img = cv2.imread(file_path)
            if img is not None:
                self.original_color_image = img.copy()
                # Convert to grayscale for processing
                if len(img.shape) == 3:
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                else:
                    gray = img
                
                # Resize for display
                display_img = self.resize_for_display(gray)
                
                # Update UI in main thread
                self.root.after(0, self._update_original_display, display_img, file_path)
                
                self.original_image = gray
                self.entanglement_points = []  # Reset entanglement points
                self.process_image()
                
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, lambda: self.status_label.config(text=error_msg))
        finally:
            self.root.after(0, self.progress.stop)
    
    def _update_original_display(self, display_img, file_path):
        photo = ImageTk.PhotoImage(display_img)
        self.original_label.config(image=photo, text="")
        self.original_label.image = photo
        self.status_label.config(text=f"Loaded: {os.path.basename(file_path)}")
    
    def process_image(self, return_result=False):
        if self.original_image is None:
            return None
            
        algorithm = self.algo_var.get()
        
        try:
            if algorithm == "frequency":
                result = self.frequency_domain_coloring()
            elif algorithm == "wave":
                result = self.wave_interference_coloring()
            elif algorithm == "fractal":
                result = self.fractal_noise_coloring()
            elif algorithm == "edge":
                result = self.edge_aware_coloring()
            elif algorithm == "histogram":
                result = self.histogram_matching_coloring()
            elif algorithm == "neural":
                result = self.neural_style_coloring()   
            elif algorithm == "semantic":
                result = self.semantic_coloring()
            elif algorithm == "quantum":
                result = self.quantum_wavefunction_coloring()
            elif algorithm == "quantum_entanglement":  # NEW: Quantum Entanglement algorithm
                result = self.quantum_entanglement_coloring()
            
            if not return_result:
                self.processed_image = result
                self.save_to_history()  # NEW: Save to history
                self.update_processed_display()
            else:
                return result
                
        except Exception as e:
            self.status_label.config(text=f"Processing error: {str(e)}")
            return None
        
    def run_segmentation(self, gray):
        """
        Run DeepLab segmentation on the original color image (or gray fallback).
        Returns seg_map (H, W) with class IDs, or None on failure.
        """
        if self.seg_model is None:
            return None

        try:
            # Prefer original color image for better segmentation, if available
            if hasattr(self, "original_color_image") and self.original_color_image is not None:
                color = cv2.cvtColor(self.original_color_image, cv2.COLOR_BGR2RGB)
            else:
                # Fallback: build RGB image from grayscale
                color = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

            img_pil = Image.fromarray(color)
            tensor = self.seg_transform(img_pil).unsqueeze(0).to(self.device)

            with torch.no_grad():
                out = self.seg_model(tensor)["out"][0]  # (C,H,W)
            seg_map = out.argmax(0).cpu().numpy().astype(np.uint8)
            return seg_map
        except Exception as e:
            print("Segmentation error:", e)
            return None
    
    def semantic_coloring(self):
        gray = self.original_image
        if gray is None:
            return None
        h, w = gray.shape

        # --- 0) normalize grayscale ---
        normalized = gray.astype(float) / 255.0

        # --- 1) try model-based segmentation (person / vegetation) ---
        seg = None
        if hasattr(self, "seg_model") and self.seg_model is not None:
            seg = self.run_segmentation(gray)

        # --- 2) Heuristic segmentation (always computed as baseline) ---
        # edges and texture
        edges = cv2.Canny(gray, 50, 150)
        edges_blur = cv2.GaussianBlur(edges.astype(float), (9, 9), 2)
        edges_norm = (edges_blur / (edges_blur.max() + 1e-9))

        # local variance (to detect textured regions like trees/buildings)
        mean = cv2.blur(gray.astype(float), (25, 25))
        mean_sq = cv2.blur((gray.astype(float) ** 2), (25, 25))
        variance = np.clip(mean_sq - mean ** 2, 0, None)
        variance_norm = variance / (variance.max() + 1e-9)

        # vertical/horizontal gradients
        gy, gx = np.gradient(normalized)
        grad_mag = np.sqrt(gx**2 + gy**2)

        # sky: top region that is bright and low edge density
        top_region = slice(0, int(h * 0.35))
        sky_mask_bool = np.zeros_like(gray, dtype=bool)
        cand_sky = (normalized > np.percentile(normalized, 55)) & (edges_norm < 0.12)
        sky_mask_bool[top_region, :] = cand_sky[top_region, :]

        # water: bottom region with low variance and strong horizontalness (low vertical gradient)
        bottom_region = slice(int(h * 0.45), h)
        low_variance = variance_norm < 0.012
        low_vert_grad = np.abs(gy) < 0.08
        cand_water = low_variance & low_vert_grad & (normalized > 0.05)
        water_mask_bool = np.zeros_like(gray, dtype=bool)
        water_mask_bool[bottom_region, :] = cand_water[bottom_region, :]

        # tree/building: high variance and edge density
        tree_mask_bool = (variance_norm > 0.02) | (edges_norm > 0.18)
        tree_mask_bool = tree_mask_bool & (~sky_mask_bool) & (~water_mask_bool)

        # person-like (heuristic): small foreground in center
        cx, cy = w // 2, h // 2
        center_window = (slice(max(0, cy - h//6), min(h, cy + h//6)),
                         slice(max(0, cx - w//6), min(w, cx + w//6)))
        person_mask_bool = np.zeros_like(gray, dtype=bool)
        center_variance = variance_norm[center_window]
        if center_variance.mean() > 0.005:
            _, thresh = cv2.threshold(edges.astype(np.uint8), 10, 255, cv2.THRESH_BINARY)
            kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
            dil = cv2.dilate(thresh, kernel, iterations=2)
            mask_cc = (dil > 0)
            person_mask_bool[center_window] = mask_cc[center_window]

        # ground: everything else
        combined_foreground = sky_mask_bool | water_mask_bool | tree_mask_bool | person_mask_bool
        ground_mask_bool = ~combined_foreground

        # Convert boolean masks to smooth float masks
        k = max(15, int(min(h, w) * 0.02))
        sky_mask    = cv2.GaussianBlur((sky_mask_bool.astype(np.uint8)    * 255), (k | 1, k | 1), 0) / 255.0
        water_mask  = cv2.GaussianBlur((water_mask_bool.astype(np.uint8)  * 255), (k | 1, k | 1), 0) / 255.0
        tree_mask   = cv2.GaussianBlur((tree_mask_bool.astype(np.uint8)   * 255), (k | 1, k | 1), 0) / 255.0
        person_mask = cv2.GaussianBlur((person_mask_bool.astype(np.uint8) * 255), (k | 1, k | 1), 0) / 255.0
        ground_mask = cv2.GaussianBlur((ground_mask_bool.astype(np.uint8) * 255), (k | 1, k | 1), 0) / 255.0

        # Base weights from heuristics
        sky_w    = sky_mask
        water_w  = water_mask
        tree_w   = tree_mask
        person_w = person_mask
        ground_w = ground_mask

        # --- 3) Refine with model output if available ---
        # NOTE: torchvision's default DeepLab MobileNet uses VOC labels, not sky/water.
        # We only trust PERSON (15) and POTTED PLANT (16) as "vegetation".
        if seg is not None:
            seg = seg.astype(np.int32)
            PERSON_ID = 15
            PLANT_ID  = 16   # as a weak proxy for vegetation

            person_m = (seg == PERSON_ID).astype(float)
            tree_m   = (seg == PLANT_ID).astype(float)

            if person_m.max() > 0:
                person_m = cv2.GaussianBlur(person_m, (k | 1, k | 1), 0)
                person_m /= (person_m.max() + 1e-9)
                # Strongly favor model prediction but keep a bit of heuristic
                person_w = np.clip(person_m * 0.9 + person_w * 0.1, 0.0, 1.0)

            if tree_m.max() > 0:
                tree_m = cv2.GaussianBlur(tree_m, (k | 1, k | 1), 0)
                tree_m /= (tree_m.max() + 1e-9)
                tree_w = np.clip(tree_m * 0.9 + tree_w * 0.1, 0.0, 1.0)

        # Normalize so all region weights sum to 1 (soft assignment)
        mask_stack = np.stack([sky_w, water_w, tree_w, person_w, ground_w], axis=2)
        mask_stack = np.clip(mask_stack, 0, None)
        mask_sum = np.clip(mask_stack.sum(axis=2, keepdims=True), 1e-9, None)
        mask_stack = mask_stack / mask_sum

        sky_w, water_w, tree_w, person_w, ground_w = (
            mask_stack[:, :, 0],
            mask_stack[:, :, 1],
            mask_stack[:, :, 2],
            mask_stack[:, :, 3],
            mask_stack[:, :, 4],
        )

        # --- 4) multi-scale semantic_map (your original logic) ---
        blur1 = cv2.GaussianBlur(gray, (21, 21), 5).astype(float)   / 255.0
        blur2 = cv2.GaussianBlur(gray, (51, 51), 15).astype(float)  / 255.0
        blur3 = cv2.GaussianBlur(gray, (101, 101), 30).astype(float) / 255.0

        f = max(0.1, float(self.freq_scale.get()))
        semantic_map = (blur1 * 0.45 + blur2 * 0.35 + blur3 * 0.2)
        semantic_map = np.clip(semantic_map ** (1.0 / f), 0, 1)

        animated = 0.5 + 0.5 * np.sin(self.time_offset * 2.0)
        semantic_map = np.clip(semantic_map * (0.85 + 0.3 * animated), 0, 1)

        # --- 5) region palette mapping (per-region palettes) ---
        sky_palette    = self.semantic_region_palettes['sky']
        water_palette  = self.semantic_region_palettes['water']
        tree_palette   = self.semantic_region_palettes['tree']
        ground_palette = self.semantic_region_palettes['ground']
        person_palette = self.semantic_region_palettes['person']

        def pal_to_rgb(pal):
            r, g, b = self.hex_to_rgb(pal[0])  # use first color for tint
            return np.array([r, g, b], dtype=float) / 255.0

        sky_rgb    = pal_to_rgb(sky_palette)
        water_rgb  = pal_to_rgb(water_palette)
        tree_rgb   = pal_to_rgb(tree_palette)
        ground_rgb = pal_to_rgb(ground_palette)
        person_rgb = pal_to_rgb(person_palette)

        # base grayscale contribution (keeps realism)
        base = np.stack([normalized, normalized, normalized], axis=2) * 0.6

        # semantic intensity
        sem = semantic_map[..., None] * 0.9  # (h,w,1)

        # region colors (each is (h,w,3))
        sky_color    = (sem * sky_rgb)    * sky_w[..., None]
        water_color  = (sem * water_rgb)  * water_w[..., None]
        tree_color   = (sem * tree_rgb)   * tree_w[..., None]
        person_color = (sem * person_rgb) * person_w[..., None]
        ground_color = (sem * ground_rgb) * ground_w[..., None]

        colored = base + sky_color + water_color + tree_color + person_color + ground_color

        # subtle additional edge-based boost for trees/buildings
        try:
            edges = cv2.Canny(gray, 60, 160).astype(float) / 255.0
            edges_blur = cv2.GaussianBlur(edges, (7, 7), 2)
            edge_boost = edges_blur[..., None] * (tree_rgb * 0.25)[None, None, :]
            colored = colored + edge_boost * tree_w[..., None]
        except Exception:
            pass

        # --- 6) Contrast + clip ---
        contrast = float(self.contrast_scale.get())
        colored = np.clip(colored * 255.0 * contrast, 0, 255).astype(np.uint8)

        return colored

    def update_color_picker(self, event):
        """Update floating magnifier following the cursor"""
        if self.original_image is None and self.processed_image is None:
            return

        widget = event.widget

        if not hasattr(widget, "image"):
            return

        img = self.original_image if widget is self.original_label else self.processed_image
        if img is None:
            return

        try:
            pil_img = widget.image._PhotoImage__photo
            img_width = pil_img.width()
            img_height = pil_img.height()
        except Exception:
            return

        x, y = event.x, event.y

        if x < 0 or y < 0 or x >= img_width or y >= img_height:
            return

        h, w = img.shape[:2]
        scale_w = w / img_width
        scale_h = h / img_height

        img_x = int(x * scale_w)
        img_y = int(y * scale_h)

        if img_x < 0 or img_y < 0 or img_x >= w or img_y >= h:
            return

        if len(img.shape) == 2:
            r = g = b = int(img[img_y, img_x])
        else:
            r, g, b = [int(v) for v in img[img_y, img_x]]

        if not hasattr(self, 'color_picker_canvas'):
            self.color_picker_canvas = tk.Canvas(
                self.root,
                width=90,
                height=50,
                highlightthickness=1,
                bg='white'
            )

        self.color_picker_canvas.place(
            x=event.x_root + 10,
            y=event.y_root + 10
        )
        self.color_picker_canvas.delete("all")
        self.color_picker_canvas.create_rectangle(
            5, 5, 35, 35,
            fill=f'#{r:02x}{g:02x}{b:02x}',
            outline='black'
        )
        self.color_picker_canvas.create_text(45, 5, anchor='nw', text=f"R:{r}", font=('Arial', 8))
        self.color_picker_canvas.create_text(45, 18, anchor='nw', text=f"G:{g}", font=('Arial', 8))
        self.color_picker_canvas.create_text(45, 31, anchor='nw', text=f"B:{b}", font=('Arial', 8))
    def hide_color_picker(self, event=None):
        """Hide the floating color picker when cursor leaves"""
        if hasattr(self, 'color_picker_canvas'):
            self.color_picker_canvas.place_forget()

    def pick_color(self, event):
        """Pick the current color and update the palette (optional)"""
        if self.original_image is None:
            return

        widget = event.widget
        x, y = event.x, event.y

        pil_img = widget.image._PhotoImage__photo
        img_width = pil_img.width()
        img_height = pil_img.height()

        img = self.original_image if widget == self.original_label else self.processed_image
        if img is None:
            return

        h, w = img.shape[:2]
        scale_w = w / img_width
        scale_h = h / img_height

        img_x = int(x * scale_w)
        img_y = int(y * scale_h)

        if img_x >= w or img_y >= h:
            return

    # Get pixel color
        if len(img.shape) == 2:
            r = g = b = img[img_y, img_x]
        else:
            r, g, b = img[img_y, img_x]

    # Example: update current palette first color with picked color
        if self.algo_var.get() == "semantic":
        # Update the 'sky' region for demo
            self.semantic_region_palettes['sky'][0] = f'#{r:02x}{g:02x}{b:02x}'
        else:
            self.color_palettes[self.current_palette][0] = f'#{r:02x}{g:02x}{b:02x}'

        self.process_image()

    def frequency_domain_coloring(self):
        gray = self.original_image
        h, w = gray.shape
        
        # FFT transformation
        f_transform = np.fft.fft2(gray.astype(float))
        f_shift = np.fft.fftshift(f_transform)
        
        # Create frequency filters
        y, x = np.ogrid[-h//2:h//2, -w//2:w//2]
        r = np.sqrt(x**2 + y**2)
        
        freq_scale = self.freq_scale.get()
        
        # Multiple frequency bands
        low_pass = np.exp(-(r / (0.3 * min(h, w) * freq_scale))**2)
        high_pass = 1 - np.exp(-(r / (0.1 * min(h, w) * freq_scale))**2)
        band_pass = np.exp(-((r - 0.2 * min(h, w)) / (0.1 * min(h, w)))**2)
        
        # Apply filters in frequency domain
        colors = []
        palette = self.color_palettes[self.current_palette]
        
        for i, color_weight in enumerate([low_pass, band_pass, high_pass]):
            filtered = f_shift * color_weight
            f_ishift = np.fft.ifftshift(filtered)
            img_back = np.real(np.fft.ifft2(f_ishift))
            
            # Normalize and apply color
            normalized = (img_back - img_back.min()) / (img_back.max() - img_back.min())
            colors.append(normalized)
        
        # Combine color channels
        r_channel = colors[0] * self.hex_to_rgb(palette[0])[0] / 255.0
        g_channel = colors[1] * self.hex_to_rgb(palette[1])[1] / 255.0
        b_channel = colors[2] * self.hex_to_rgb(palette[2])[2] / 255.0
        
        colored = np.stack([r_channel, g_channel, b_channel], axis=2)
        colored = np.clip(colored * 255 * self.contrast_scale.get(), 0, 255).astype(np.uint8)
        
        return colored
    
    def wave_interference_coloring(self):
        gray = self.original_image
        h, w = gray.shape
        normalized = gray.astype(float) / 255.0
        
        time_phase = self.time_offset
        freq_scale = self.freq_scale.get()
        
        y_coords, x_coords = np.meshgrid(np.arange(h), np.arange(w), indexing='ij')
        
        # Complex wave interference patterns
        waves = []
        palette = self.color_palettes[self.current_palette]
        
        for i in range(3):
            # Multiple wave sources with different frequencies and phases
            wave1 = np.sin(freq_scale * 0.02 * x_coords + time_phase + i * np.pi/2)
            wave2 = np.cos(freq_scale * 0.015 * y_coords + time_phase * 1.3 + i * np.pi/3)
            wave3 = np.sin(freq_scale * 0.025 * (x_coords + y_coords) + time_phase * 0.7 + i * np.pi/4)
            
            # Interference pattern
            combined = (wave1 + wave2 + wave3) / 3.0
            waves.append(combined)
        
        # Apply colors from palette
        r = normalized * (0.5 + 0.5 * waves[0]) * self.hex_to_rgb(palette[0])[0] / 255.0
        g = normalized * (0.5 + 0.5 * waves[1]) * self.hex_to_rgb(palette[1])[1] / 255.0
        b = normalized * (0.5 + 0.5 * waves[2]) * self.hex_to_rgb(palette[2])[2] / 255.0
        
        colored = np.stack([r, g, b], axis=2)
        colored = np.clip(colored * 255 * self.contrast_scale.get(), 0, 255).astype(np.uint8)
        
        return colored
    
    def fractal_noise_coloring(self):
        gray = self.original_image
        h, w = gray.shape
        
        # Generate fractal noise using multiple octaves
        noise = np.zeros((h, w))
        for octave in range(4):
            scale = 2 ** octave
            octave_h, octave_w = h//scale, w//scale
            if octave_h < 2 or octave_w < 2:
                break
            octave_noise = np.random.randn(octave_h, octave_w)
            octave_noise = cv2.resize(octave_noise, (w, h))
            noise += octave_noise / (scale ** 0.7)
        
        normalized_gray = gray.astype(float) / 255.0
        palette = self.color_palettes[self.current_palette]
        
        # Use noise to modulate colors
        r = normalized_gray * (0.5 + 0.5 * np.sin(noise + self.time_offset)) * self.hex_to_rgb(palette[0])[0] / 255.0
        g = normalized_gray * (0.5 + 0.5 * np.sin(noise * 1.3 + self.time_offset + 2)) * self.hex_to_rgb(palette[1])[1] / 255.0
        b = normalized_gray * (0.5 + 0.5 * np.sin(noise * 1.7 + self.time_offset + 4)) * self.hex_to_rgb(palette[2])[2] / 255.0
        
        colored = np.stack([r, g, b], axis=2)
        colored = np.clip(colored * 255 * self.contrast_scale.get(), 0, 255).astype(np.uint8)
        
        return colored
    
    def edge_aware_coloring(self):
        gray = self.original_image
        
        # Enhanced edge detection
        edges = cv2.Canny(gray, 50, 150)
        edges_smooth = gaussian_filter(edges.astype(float), sigma=1.5)
        
        # Distance transform for edge influence
        dist_transform = cv2.distanceTransform(255 - edges, cv2.DIST_L2, 5)
        edge_influence = 1.0 - np.clip(dist_transform / 50.0, 0, 1)
        
        normalized = gray.astype(float) / 255.0
        palette = self.color_palettes[self.current_palette]
        
        # Create base color layers
        r_base = normalized * self.hex_to_rgb(palette[0])[0] / 255.0
        g_base = normalized * self.hex_to_rgb(palette[1])[1] / 255.0
        b_base = normalized * self.hex_to_rgb(palette[2])[2] / 255.0
        
        # Enhance edges with different colors
        edge_boost = edge_influence * (0.3 + 0.2 * np.sin(self.time_offset * 3))
        
        r = np.clip(r_base + edge_boost * self.hex_to_rgb(palette[1])[0] / 255.0, 0, 1)
        g = np.clip(g_base + edge_boost * self.hex_to_rgb(palette[2])[1] / 255.0, 0, 1)
        b = np.clip(b_base + edge_boost * self.hex_to_rgb(palette[0])[2] / 255.0, 0, 1)
        
        colored = np.stack([r, g, b], axis=2)
        colored = np.clip(colored * 255 * self.contrast_scale.get(), 0, 255).astype(np.uint8)
        
        return colored
    
    def histogram_matching_coloring(self):
        gray = self.original_image
        
        # Create multiple histogram transformations
        hist, bins = np.histogram(gray.flatten(), 256, [0,256])
        cdf = hist.cumsum()
        cdf_normalized = cdf / cdf.max()
        
        # Generate different mappings for each channel
        mappings = []
        for i in range(3):
            # Create non-linear mapping
            mapping = np.interp(cdf_normalized, 
                              np.linspace(0, 1, 256),
                              np.linspace(0, 1, 256) ** (1.0 + i * 0.3))
            mappings.append(mapping)
        
        # Apply mappings
        normalized = gray.astype(float) / 255.0
        palette = self.color_palettes[self.current_palette]
        
        r = np.interp(normalized, np.linspace(0, 1, 256), mappings[0]) * self.hex_to_rgb(palette[0])[0] / 255.0
        g = np.interp(normalized, np.linspace(0, 1, 256), mappings[1]) * self.hex_to_rgb(palette[1])[1] / 255.0
        b = np.interp(normalized, np.linspace(0, 1, 256), mappings[2]) * self.hex_to_rgb(palette[2])[2] / 255.0
        
        colored = np.stack([r, g, b], axis=2)
        colored = np.clip(colored * 255 * self.contrast_scale.get(), 0, 255).ast(np.uint8)
        
        return colored
    
    def neural_style_coloring(self):
        # Simulated neural style transfer using feature-like filters
        gray = self.original_image
        
        # Multiple Gabor filter responses (simulating neural responses)
        kernels = []
        for theta in np.arange(0, np.pi, np.pi/4):
            kernel = cv2.getGaborKernel((21, 21), 5.0, theta, 10.0, 0.5, 0, ktype=cv2.CV_32F)
            kernels.append(kernel)
        
        # Apply filters
        responses = []
        for kernel in kernels:
            filtered = cv2.filter2D(gray.astype(np.float32), -1, kernel)
            responses.append(filtered)
        
        # Combine responses
        feature_map = np.mean(responses, axis=0)
        feature_map = (feature_map - feature_map.min()) / (feature_map.max() - feature_map.min())
        
        normalized = gray.astype(float) / 255.0
        palette = self.color_palettes[self.current_palette]
        
        # Create artistic color mapping
        r = (normalized * 0.7 + feature_map * 0.3) * self.hex_to_rgb(palette[0])[0] / 255.0
        g = (normalized * 0.5 + feature_map * 0.5) * self.hex_to_rgb(palette[1])[1] / 255.0
        b = (normalized * 0.3 + feature_map * 0.7) * self.hex_to_rgb(palette[2])[2] / 255.0
        
        colored = np.stack([r, g, b], axis=2)
        colored = np.clip(colored * 255 * self.contrast_scale.get(), 0, 255).astype(np.uint8)
        
        return colored
    
    def hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    def resize_for_display(self, img, max_size=600):
        # Handle both grayscale (2D) and color (3D) images
        if len(img.shape) == 3:
            h, w, _ = img.shape
        else:
            h, w = img.shape
            
        if max(h, w) > max_size:
            scale = max_size / max(h, w)
            new_w, new_h = int(w * scale), int(h * scale)
            img_resized = cv2.resize(img, (new_w, new_h))
        else:
            img_resized = img
        
        if len(img_resized.shape) == 2:
            img_pil = Image.fromarray(img_resized).convert('RGB')
        else:
            img_pil = Image.fromarray(img_resized)
        
        return img_pil
    
    def update_processed_display(self):
        if self.processed_image is not None:
            try:
                display_img = self.resize_for_display(self.processed_image)
                photo = ImageTk.PhotoImage(display_img)
                self.processed_label.config(image=photo, text="")
                self.processed_label.image = photo
            except Exception as e:
                self.status_label.config(text=f"Display error: {str(e)}")
    
    def algorithm_changed(self):
        self.process_image()
    
    def palette_changed(self, palette_name):
        # NEW: Start smooth color transition
        if not self.transition_active and self.processed_image is not None:
            self.transition_active = True
            self.transition_from = self.current_palette
            self.transition_to = palette_name
            self.transition_progress = 0
            self.animate_color_transition()
        else:
            # Immediate change if no transition possible
            if self.algo_var.get() == "semantic":
                # Only update the corresponding region
                region = self.palette_to_region.get(palette_name, 'sky')
                self.semantic_region_palettes[region] = self.color_palettes[palette_name]
            else:
                # For non-semantic algorithms, change main palette
                self.current_palette = palette_name

            self.process_image()

        # Optional: Update title color
        self.title_label.config(fg=self.color_palettes[palette_name][0])
    
    def animate_color_transition(self):
        """Animate smooth transition between color palettes"""
        if self.transition_active and self.transition_progress < 1.0:
            self.transition_progress += 0.1
            
            # Interpolate between palettes
            from_palette = self.color_palettes[self.transition_from]
            to_palette = self.color_palettes[self.transition_to]
            
            # Create intermediate palette
            intermediate_palette = []
            for i in range(3):
                from_rgb = self.hex_to_rgb(from_palette[i])
                to_rgb = self.hex_to_rgb(to_palette[i])
                
                # Linear interpolation
                r = int(from_rgb[0] + (to_rgb[0] - from_rgb[0]) * self.transition_progress)
                g = int(from_rgb[1] + (to_rgb[1] - from_rgb[1]) * self.transition_progress)
                b = int(from_rgb[2] + (to_rgb[2] - from_rgb[2]) * self.transition_progress)
                
                intermediate_palette.append(f'#{r:02x}{g:02x}{b:02x}')
            
            # Apply intermediate palette
            temp_palette = self.current_palette
            self.current_palette = "transition"
            self.color_palettes["transition"] = intermediate_palette
            
            self.process_image()
            
            # Restore actual palette name
            self.current_palette = temp_palette
            
            # Continue animation
            self.root.after(50, self.animate_color_transition)
        else:
            # Transition complete
            self.transition_active = False
            if self.algo_var.get() == "semantic":
                region = self.palette_to_region.get(self.transition_to, 'sky')
                self.semantic_region_palettes[region] = self.color_palettes[self.transition_to]
            else:
                self.current_palette = self.transition_to
            
            self.process_image()

    def start_animation(self):
        if self.original_image is None:
            self.status_label.config(text="Please load an image first!")
            return
            
        if self.animation_running:
            return
            
        self.animation_running = True
        self.status_label.config(text="Animation running - Real-time color transformation active")
        
        self.animation_thread = threading.Thread(target=self.animation_loop, daemon=True)
        self.animation_thread.start()
    
    def stop_animation(self):
        self.animation_running = False
        self.status_label.config(text="Animation stopped")
    
    def animation_loop(self):
        while self.animation_running:
            try:
                speed = self.speed_scale.get() / 5.0
                self.time_offset += 0.05 * speed
                
                self.process_image()
                time.sleep(0.03)
            except Exception as e:
                self.status_label.config(text=f"Animation error: {str(e)}")
                break
    
    def save_results(self):
        if self.processed_image is None:
            self.status_label.config(text="No processed image to save!")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")])
        
        if filename:
            # Convert RGB to BGR for OpenCV saving
            save_image = cv2.cvtColor(self.processed_image, cv2.COLOR_RGB2BGR)
            cv2.imwrite(filename, save_image)
            self.status_label.config(text=f"Image saved as {os.path.basename(filename)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedQuantumColorizer(root)
    root.mainloop()
