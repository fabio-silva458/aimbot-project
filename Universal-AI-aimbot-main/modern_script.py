import cv2
import torch
import numpy as np
import mss
import time
import threading
import asyncio
from typing import Optional, List, Dict, Tuple
from dataclasses import dataclass
from pathlib import Path
import mouse
import keyboard
from ultralytics import YOLO
# from numba import jit  # Removed due to compatibility issues
from rich.console import Console
from loguru import logger
from config_manager import ConfigManager

# Initialize rich console for beautiful output
console = Console()

@dataclass
class Target:
    """Modern target data structure"""
    bbox: Tuple[int, int, int, int]
    center: Tuple[int, int]
    confidence: float
    class_id: int
    timestamp: float

class ModernAimbot:
    """Modernized aimbot with improved performance and usability"""
    
    def __init__(self, config_path: str = 'config.json'):
        self.config = ConfigManager(config_path)
        self.console = Console()
        
        # State management
        self.aimbot_enabled = False
        self.locked_target: Optional[Target] = None
        self.model: Optional[YOLO] = None
        self.screen_capture: Optional[mss.mss] = None
        
        # Performance tracking
        self.fps_counter = 0
        self.last_fps_time = time.time()
        self.current_fps = 0
        
        # Threading
        self.capture_thread: Optional[threading.Thread] = None
        self.processing_thread: Optional[threading.Thread] = None
        self.running = False
        
        # Screen setup
        self._setup_screen_capture()
        
        # Load model
        self._load_model()
        
        # Setup input handlers
        self._setup_input_handlers()
        
        logger.info("Modern Aimbot initialized successfully")
    
    def _setup_screen_capture(self):
        """Setup modern screen capture with MSS"""
        try:
            self.screen_capture = mss.mss()
            
            # Get screen dimensions
            monitor = self.screen_capture.monitors[1]  # Primary monitor
            screen_width = monitor['width']
            screen_height = monitor['height']
            
            # Calculate capture region
            capture_size = self.config.get('aimbot.capture_size', 450)
            region_left = (screen_width - capture_size) // 2
            region_top = (screen_height - capture_size) // 2
            
            self.capture_region = {
                'top': region_top,
                'left': region_left,
                'width': capture_size,
                'height': capture_size
            }
            
            logger.info(f"Screen capture region: {self.capture_region}")
            
        except Exception as e:
            logger.error(f"Failed to setup screen capture: {e}")
            raise
    
    def _load_model(self):
        """Load modern YOLO model"""
        try:
            model_name = self.config.get('model.model_name', 'yolov8n.pt')
            use_cuda = self.config.get('performance.use_cuda', True)
            
            # Use YOLOv8 instead of YOLOv5 for better performance
            if model_name.startswith('yolov5'):
                model_name = model_name.replace('yolov5', 'yolov8')
                logger.warning(f"Updated model name to modern version: {model_name}")
            
            self.model = YOLO(model_name)
            
            # Set confidence threshold
            self.model.conf = self.config.get('model.confidence_threshold', 0.5)
            
            logger.info(f"Loaded model: {model_name}")
            logger.info(f"Confidence threshold: {self.model.conf}")
            
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    def _setup_input_handlers(self):
        """Setup modern input handlers"""
        try:
            # Modern mouse control - fix callback signature
            def mouse_callback(x, y, button, pressed):
                return self._on_mouse_click(x, y, button, pressed)
            
            mouse.on_button(mouse_callback, buttons=(mouse.LEFT, mouse.RIGHT), types=(mouse.DOWN, mouse.UP))
            
            # Modern keyboard control
            keyboard.on_press_key('q', self._on_quit_key)
            
            logger.info("Input handlers setup complete")
            
        except Exception as e:
            logger.error(f"Failed to setup input handlers: {e}")
            raise
    
    def _on_mouse_click(self, x: int, y: int, button: int, pressed: bool):
        """Modern mouse click handler"""
        activation_button = self.config.get('controls.activation_button', 'right')
        
        if activation_button == 'right' and button == mouse.RIGHT:
            self.aimbot_enabled = pressed
        elif activation_button == 'left' and button == mouse.LEFT:
            self.aimbot_enabled = pressed
        
        logger.debug(f"Aimbot {'enabled' if self.aimbot_enabled else 'disabled'}")
    
    def _on_quit_key(self, key):
        """Modern quit key handler"""
        logger.info("Quit key pressed, shutting down...")
        self.running = False
    
    def _calculate_distance(self, x1: float, y1: float, x2: float, y2: float) -> float:
        """Distance calculation for better performance"""
        return np.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    
    def _detect_targets(self, frame: np.ndarray) -> List[Target]:
        """Modern target detection with YOLOv8"""
        try:
            results = self.model(frame, verbose=False)
            targets = []
            allowed_classes = self.config.get('model.allowed_classes', [0])
            
            for result in results:
                boxes = result.boxes
                if boxes is not None:
                    for box in boxes:
                        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                        conf = box.conf[0].cpu().numpy()
                        cls = int(box.cls[0].cpu().numpy())
                        
                        if conf < self.model.conf or cls not in allowed_classes:
                            continue
                        
                        center = (int((x1 + x2) / 2), int((y1 + y2) / 2))
                        target = Target(
                            bbox=(int(x1), int(y1), int(x2), int(y2)),
                            center=center,
                            confidence=float(conf),
                            class_id=cls,
                            timestamp=time.time()
                        )
                        targets.append(target)
            
            return targets
            
        except Exception as e:
            logger.error(f"Target detection failed: {e}")
            return []
    
    def _update_target_lock(self, targets: List[Target]):
        """Modern target locking with improved tracking"""
        if not targets:
            self.locked_target = None
            return
        
        target_lock_threshold = self.config.get('aimbot.target_lock_threshold', 20)
        
        # If we have a locked target, try to maintain it
        if self.locked_target is not None:
            best_match = None
            best_distance = float('inf')
            
            for target in targets:
                distance = self._calculate_distance(
                    self.locked_target.center[0], self.locked_target.center[1],
                    target.center[0], target.center[1]
                )
                
                if distance < target_lock_threshold and distance < best_distance:
                    best_distance = distance
                    best_match = target
            
            if best_match is not None:
                self.locked_target = best_match
                return
            else:
                self.locked_target = None
        
        # Find new target closest to center
        frame_center = (self.capture_region['width'] // 2, self.capture_region['height'] // 2)
        best_target = None
        best_distance = float('inf')
        
        for target in targets:
            distance = self._calculate_distance(
                target.center[0], target.center[1],
                frame_center[0], frame_center[1]
            )
            
            if distance < best_distance:
                best_distance = distance
                best_target = target
        
        self.locked_target = best_target
    
    def _move_mouse_to_target(self, target: Target):
        """Modern mouse movement with improved smoothness"""
        try:
            smoothness = self.config.get('aimbot.smoothness', 2)
            head_offset = self.config.get('aimbot.head_offset', -15)
            
            # Calculate absolute target position
            absolute_x = self.capture_region['left'] + target.center[0]
            absolute_y = self.capture_region['top'] + target.center[1] + head_offset
            
            # Get current mouse position
            current_pos = mouse.get_position()
            
            # Calculate movement
            dx = absolute_x - current_pos[0]
            dy = absolute_y - current_pos[1]
            
            # Apply smoothness
            move_x = int(dx * smoothness)
            move_y = int(dy * smoothness)
            
            # Move mouse if movement is significant
            if abs(move_x) >= 1 or abs(move_y) >= 1:
                mouse.move(move_x, move_y, absolute=False)
            
        except Exception as e:
            logger.error(f"Mouse movement failed: {e}")
    
    def _capture_frame(self) -> Optional[np.ndarray]:
        """Modern frame capture with MSS"""
        try:
            screenshot = self.screen_capture.grab(self.capture_region)
            frame = np.array(screenshot)
            return cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
        except Exception as e:
            logger.error(f"Frame capture failed: {e}")
            return None
    
    def _draw_ui(self, frame: np.ndarray):
        """Modern UI rendering with better visuals"""
        try:
            # Draw targets
            for target in self._detect_targets(frame):
                x1, y1, x2, y2 = target.bbox
                conf = target.confidence
                
                # Color based on lock status
                color = (0, 0, 255) if self.locked_target == target else (0, 255, 0)
                
                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                
                # Draw confidence
                cv2.putText(frame, f"{conf:.2f}", (x1, max(y1 - 5, 0)),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            
            # Draw FPS
            if self.config.get('display.show_fps', True):
                cv2.putText(frame, f"FPS: {self.current_fps:.1f}", (10, 20),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            
            # Draw aimbot status
            status_color = (0, 255, 0) if self.aimbot_enabled else (0, 0, 255)
            cv2.putText(frame, f"Aimbot: {'ON' if self.aimbot_enabled else 'OFF'}", (10, 45),
                      cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)
            
            # Draw target info
            if self.config.get('display.show_target_info', True) and self.locked_target:
                info_text = f"Target: {self.locked_target.center} Conf: {self.locked_target.confidence:.2f}"
                cv2.putText(frame, info_text, (10, 70),
                          cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            
        except Exception as e:
            logger.error(f"UI rendering failed: {e}")
    
    def _update_fps(self):
        """Update FPS counter"""
        self.fps_counter += 1
        current_time = time.time()
        
        if current_time - self.last_fps_time >= 1.0:
            self.current_fps = self.fps_counter
            self.fps_counter = 0
            self.last_fps_time = current_time
    
    def run(self):
        """Main execution loop with modern async processing"""
        try:
            self.running = True
            logger.info("Starting modern aimbot...")
            
            # Setup display window
            window_name = self.config.get('display.window_name', 'Modern Aimbot')
            cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
            
            if self.config.get('display.window_topmost', True):
                cv2.setWindowProperty(window_name, cv2.WND_PROP_TOPMOST, 1)
            
            console.print("[green]Modern Aimbot started successfully![/green]")
            console.print("[yellow]Controls:[/yellow]")
            console.print("  • Right Mouse Button: Toggle aimbot")
            console.print("  • 'q' Key: Quit")
            
            while self.running:
                # Capture frame
                frame = self._capture_frame()
                if frame is None:
                    continue
                
                # Detect targets
                targets = self._detect_targets(frame)
                
                # Update target lock
                self._update_target_lock(targets)
                
                # Move mouse if aimbot is enabled and target is locked
                if self.aimbot_enabled and self.locked_target:
                    self._move_mouse_to_target(self.locked_target)
                
                # Draw UI
                self._draw_ui(frame)
                
                # Update FPS
                self._update_fps()
                
                # Display frame
                cv2.imshow(window_name, frame)
                
                # Check for quit
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            
        except KeyboardInterrupt:
            logger.info("Interrupted by user")
        except Exception as e:
            logger.error(f"Runtime error: {e}")
        finally:
            self._cleanup()
    
    def _cleanup(self):
        """Cleanup resources"""
        try:
            self.running = False
            
            if self.screen_capture:
                self.screen_capture.close()
            
            cv2.destroyAllWindows()
            
            # Stop input handlers
            mouse.unhook_all()
            keyboard.unhook_all()
            
            logger.info("Cleanup completed")
            console.print("[red]Modern Aimbot stopped[/red]")
            
        except Exception as e:
            logger.error(f"Cleanup failed: {e}")

def main():
    """Main entry point"""
    try:
        # Setup logging
        logger.add("aimbot.log", rotation="1 MB", level="INFO")
        
        # Create and run aimbot
        aimbot = ModernAimbot()
        aimbot.run()
        
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        console.print(f"[red]Fatal error: {e}[/red]")

if __name__ == "__main__":
    main()
