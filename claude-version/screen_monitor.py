# screen_monitor.py
"""
Claude Screen Monitor with Intelligent Filtering
Captures screen at 3fps, filters intelligently, sends only relevant frames to Claude
"""

import os
import time
import json
import base64
import hashlib
from io import BytesIO
from datetime import datetime
from typing import Optional, Dict, List, Tuple
from dataclasses import dataclass, asdict
from collections import deque

import anthropic
from PIL import Image, ImageChops, ImageGrab
import numpy as np
from pynput import mouse, keyboard
import pytesseract  # For OCR
import threading
import queue


@dataclass
class FrameMetadata:
    """Metadata for each captured frame"""
    timestamp: float
    frame_hash: str
    user_activity_score: float
    text_changed: bool
    significant_visual_change: bool
    app_context: str
    should_send_to_claude: bool


class ActivityTracker:
    """Tracks user activity (mouse, keyboard) to determine engagement"""
    
    def __init__(self, window_seconds: int = 10):
        self.window_seconds = window_seconds
        self.mouse_events = deque(maxlen=100)
        self.keyboard_events = deque(maxlen=100)
        self.current_app = ""
        
        # Start listeners
        self.mouse_listener = mouse.Listener(
            on_move=self._on_mouse_move,
            on_click=self._on_mouse_click
        )
        self.keyboard_listener = keyboard.Listener(
            on_press=self._on_key_press
        )
        
        self.mouse_listener.start()
        self.keyboard_listener.start()
    
    def _on_mouse_move(self, x, y):
        self.mouse_events.append(('move', time.time(), x, y))
    
    def _on_mouse_click(self, x, y, button, pressed):
        if pressed:
            self.mouse_events.append(('click', time.time(), x, y))
    
    def _on_key_press(self, key):
        self.keyboard_events.append(('press', time.time()))
    
    def get_activity_score(self) -> float:
        """
        Calculate activity score based on recent user interactions
        Returns: 0.0 (idle) to 1.0 (very active)
        """
        current_time = time.time()
        cutoff_time = current_time - self.window_seconds
        
        # Count recent events
        recent_mouse = sum(1 for event in self.mouse_events if event[1] > cutoff_time)
        recent_keys = sum(1 for event in self.keyboard_events if event[1] > cutoff_time)
        
        # Normalize (max expected: 50 mouse events, 100 key events in 10 seconds)
        mouse_score = min(recent_mouse / 50.0, 1.0)
        key_score = min(recent_keys / 100.0, 1.0)
        
        # Weighted combination (keyboard weighted higher for productivity)
        activity_score = (0.3 * mouse_score) + (0.7 * key_score)
        
        return activity_score
    
    def is_idle(self, threshold_seconds: int = 30) -> bool:
        """Check if user has been idle for threshold seconds"""
        if not self.keyboard_events and not self.mouse_events:
            return True
        
        current_time = time.time()
        last_keyboard = self.keyboard_events[-1][1] if self.keyboard_events else 0
        last_mouse = self.mouse_events[-1][1] if self.mouse_events else 0
        
        last_activity = max(last_keyboard, last_mouse)
        return (current_time - last_activity) > threshold_seconds
    
    def stop(self):
        self.mouse_listener.stop()
        self.keyboard_listener.stop()


class IntelligentFrameFilter:
    """Smart filtering to determine which frames should be sent to Claude"""
    
    def __init__(self, similarity_threshold: float = 0.95):
        self.similarity_threshold = similarity_threshold
        self.last_frame_hash = None
        self.last_ocr_text = ""
        self.last_significant_frame_time = time.time()
        self.frame_history = deque(maxlen=10)  # Keep last 10 frames for analysis
        
    def compute_frame_hash(self, image: Image.Image) -> str:
        """Compute perceptual hash of frame for quick similarity check"""
        # Resize to small size for fast hashing
        small_img = image.resize((8, 8), Image.Resampling.LANCZOS).convert('L')
        pixels = np.array(small_img).flatten()
        avg = pixels.mean()
        diff = pixels > avg
        return hashlib.md5(diff.tobytes()).hexdigest()
    
    def compute_image_similarity(self, img1: Image.Image, img2: Image.Image) -> float:
        """
        Compute similarity between two images
        Returns: 0.0 (completely different) to 1.0 (identical)
        """
        # Resize both to same size
        size = (100, 100)
        img1_small = img1.resize(size)
        img2_small = img2.resize(size)
        
        # Compute difference
        diff = ImageChops.difference(img1_small, img2_small)
        diff_array = np.array(diff)
        
        # Calculate similarity (inverse of difference)
        max_diff = 255 * size[0] * size[1] * 3  # Max possible difference
        actual_diff = diff_array.sum()
        similarity = 1.0 - (actual_diff / max_diff)
        
        return similarity
    
    def extract_text_from_frame(self, image: Image.Image) -> str:
        """Extract text using OCR for semantic change detection"""
        try:
            # Use tesseract for OCR
            text = pytesseract.image_to_string(image, config='--psm 6')
            return text.strip()
        except Exception as e:
            print(f"OCR error: {e}")
            return ""
    
    def detect_significant_changes(
        self, 
        current_frame: Image.Image,
        activity_score: float
    ) -> Tuple[bool, Dict[str, any]]:
        """
        Determine if current frame represents a significant change
        
        Returns:
            (should_send, metadata_dict)
        """
        current_time = time.time()
        frame_hash = self.compute_frame_hash(current_frame)
        
        # Initialize decision flags
        visual_change = False
        text_change = False
        time_based_send = False
        activity_based_send = False
        
        # Rule 1: Hash-based quick rejection (identical frames)
        if frame_hash == self.last_frame_hash:
            return False, {
                'reason': 'identical_hash',
                'visual_change': False,
                'text_change': False
            }
        
        # Rule 2: Compare with last frame if available
        if self.frame_history:
            last_frame = self.frame_history[-1]['image']
            similarity = self.compute_image_similarity(current_frame, last_frame)
            
            if similarity > self.similarity_threshold:
                visual_change = False
            else:
                visual_change = True
        else:
            visual_change = True  # First frame
        
        # Rule 3: OCR-based text change detection (expensive, use sparingly)
        # Only run OCR if visual change detected or high activity
        if visual_change or activity_score > 0.5:
            current_text = self.extract_text_from_frame(current_frame)
            
            # Compare text similarity (simple word-based comparison)
            current_words = set(current_text.split())
            last_words = set(self.last_ocr_text.split())
            
            if current_words and last_words:
                # Jaccard similarity
                intersection = len(current_words & last_words)
                union = len(current_words | last_words)
                text_similarity = intersection / union if union > 0 else 0
                
                if text_similarity < 0.7:  # 30% text change
                    text_change = True
            else:
                text_change = bool(current_words)  # New text appeared
            
            self.last_ocr_text = current_text
        
        # Rule 4: Time-based sending (send at least every 60 seconds of activity)
        time_since_last_send = current_time - self.last_significant_frame_time
        if time_since_last_send > 60 and activity_score > 0.3:
            time_based_send = True
        
        # Rule 5: High activity burst detection
        if activity_score > 0.8:  # Very active
            activity_based_send = True
        
        # Decision logic
        should_send = (
            visual_change or 
            text_change or 
            time_based_send or 
            activity_based_send
        )
        
        # Update state
        self.last_frame_hash = frame_hash
        self.frame_history.append({
            'image': current_frame.copy(),
            'timestamp': current_time,
            'hash': frame_hash
        })
        
        if should_send:
            self.last_significant_frame_time = current_time
        
        return should_send, {
            'visual_change': visual_change,
            'text_change': text_change,
            'time_based': time_based_send,
            'activity_based': activity_based_send,
            'activity_score': activity_score
        }


class ClaudeScreenMonitor:
    """Main orchestrator for screen monitoring and Claude integration"""
    
    def __init__(
        self, 
        api_key: str,
        fps: int = 3,
        enable_filtering: bool = True
    ):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.fps = fps
        self.frame_interval = 1.0 / fps
        self.enable_filtering = enable_filtering
        
        # Components
        self.activity_tracker = ActivityTracker()
        self.frame_filter = IntelligentFrameFilter()
        
        # State
        self.running = False
        self.frame_queue = queue.Queue(maxsize=100)
        self.conversation_history = []
        self.stats = {
            'frames_captured': 0,
            'frames_sent': 0,
            'frames_filtered': 0,
            'api_calls': 0,
            'total_cost_estimate': 0.0
        }
        
        # Threading
        self.capture_thread = None
        self.processing_thread = None
    
    def capture_screen(self) -> Image.Image:
        """Capture current screen"""
        screenshot = ImageGrab.grab()
        # Resize to reduce token usage (1920x1080 -> 1280x720)
        screenshot = screenshot.resize((1280, 720), Image.Resampling.LANCZOS)
        return screenshot
    
    def image_to_base64(self, image: Image.Image) -> str:
        """Convert PIL Image to base64 string"""
        buffered = BytesIO()
        image.save(buffered, format="PNG", optimize=True, quality=85)
        img_str = base64.b64encode(buffered.getvalue()).decode()
        return img_str
    
    def _capture_loop(self):
        """Background thread: Capture frames at specified FPS"""
        print(f"🎥 Starting screen capture at {self.fps} fps...")
        
        while self.running:
            start_time = time.time()
            
            try:
                # Capture frame
                frame = self.capture_screen()
                self.stats['frames_captured'] += 1
                
                # Get activity score
                activity_score = self.activity_tracker.get_activity_score()
                is_idle = self.activity_tracker.is_idle()
                
                # Apply intelligent filtering
                if self.enable_filtering and not is_idle:
                    should_send, metadata = self.frame_filter.detect_significant_changes(
                        frame, 
                        activity_score
                    )
                    
                    if should_send:
                        self.frame_queue.put({
                            'frame': frame,
                            'timestamp': datetime.now().isoformat(),
                            'metadata': metadata,
                            'activity_score': activity_score
                        })
                        self.stats['frames_sent'] += 1
                    else:
                        self.stats['frames_filtered'] += 1
                elif not self.enable_filtering:
                    # No filtering - send everything
                    self.frame_queue.put({
                        'frame': frame,
                        'timestamp': datetime.now().isoformat(),
                        'metadata': {},
                        'activity_score': activity_score
                    })
                    self.stats['frames_sent'] += 1
                
                # Maintain frame rate
                elapsed = time.time() - start_time
                sleep_time = max(0, self.frame_interval - elapsed)
                time.sleep(sleep_time)
                
            except Exception as e:
                print(f"❌ Capture error: {e}")
                time.sleep(1)
    
    def _processing_loop(self):
        """Background thread: Process frames and send to Claude"""
        print("🤖 Starting Claude processing loop...")
        
        while self.running:
            try:
                # Get frame from queue (blocking with timeout)
                frame_data = self.frame_queue.get(timeout=1)
                
                # Send to Claude
                self._send_to_claude(frame_data)
                
            except queue.Empty:
                continue
            except Exception as e:
                print(f"❌ Processing error: {e}")
    
    def _send_to_claude(self, frame_data: Dict):
        """Send frame to Claude API with context"""
        try:
            frame = frame_data['frame']
            timestamp = frame_data['timestamp']
            metadata = frame_data['metadata']
            activity_score = frame_data['activity_score']
            
            # Convert image to base64
            image_base64 = self.image_to_base64(frame)
            
            # Build context message
            context_info = f"""
            Timestamp: {timestamp}
            User Activity Level: {activity_score:.2f}
            Change Detected: {metadata.get('visual_change', False) or metadata.get('text_change', False)}
            """
            
            # Create message for Claude
            message_content = [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/png",
                        "data": image_base64,
                    },
                },
                {
                    "type": "text",
                    "text": f"""Analyze this screen capture and provide brief insights:
                    
{context_info}

What is the user working on? Any suggestions or observations?
Keep response concise (2-3 sentences)."""
                }
            ]
            
            # Send to Claude
            response = self.client.messages.create(
                model="claude-sonnet-4-5-20250929",
                max_tokens=200,
                messages=[
                    {"role": "user", "content": message_content}
                ]
            )
            
            # Update stats
            self.stats['api_calls'] += 1
            
            # Estimate cost (rough calculation)
            # Vision input: ~800 tokens, Output: ~100 tokens
            input_cost = (800 / 1_000_000) * 3  # $3 per million
            output_cost = (100 / 1_000_000) * 15  # $15 per million
            self.stats['total_cost_estimate'] += (input_cost + output_cost)
            
            # Extract response
            claude_response = response.content[0].text
            
            # Store in conversation history
            self.conversation_history.append({
                'timestamp': timestamp,
                'metadata': metadata,
                'claude_response': claude_response
            })
            
            # Print response
            print(f"\n{'='*60}")
            print(f"⏰ {timestamp}")
            print(f"🤖 Claude: {claude_response}")
            print(f"📊 Activity: {activity_score:.2f} | Reason: {metadata}")
            print(f"{'='*60}\n")
            
        except Exception as e:
            print(f"❌ Claude API error: {e}")
    
    def start(self):
        """Start the screen monitoring system"""
        if self.running:
            print("⚠️  Monitor already running!")
            return
        
        self.running = True
        
        # Start capture thread
        self.capture_thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.capture_thread.start()
        
        # Start processing thread
        self.processing_thread = threading.Thread(target=self._processing_loop, daemon=True)
        self.processing_thread.start()
        
        print("✅ Screen monitor started!")
        print(f"📸 Capturing at {self.fps} fps")
        print(f"🎯 Filtering: {'Enabled' if self.enable_filtering else 'Disabled'}")
        print("\nPress Ctrl+C to stop...\n")
    
    def stop(self):
        """Stop the monitoring system"""
        print("\n🛑 Stopping screen monitor...")
        self.running = False
        
        # Wait for threads
        if self.capture_thread:
            self.capture_thread.join(timeout=2)
        if self.processing_thread:
            self.processing_thread.join(timeout=2)
        
        # Stop activity tracker
        self.activity_tracker.stop()
        
        # Print stats
        self.print_stats()
        
        print("✅ Monitor stopped!")
    
    def print_stats(self):
        """Print monitoring statistics"""
        print("\n" + "="*60)
        print("📊 SESSION STATISTICS")
        print("="*60)
        print(f"Frames Captured:  {self.stats['frames_captured']}")
        print(f"Frames Sent:      {self.stats['frames_sent']}")
        print(f"Frames Filtered:  {self.stats['frames_filtered']}")
        
        if self.stats['frames_captured'] > 0:
            filter_rate = (self.stats['frames_filtered'] / self.stats['frames_captured']) * 100
            print(f"Filter Rate:      {filter_rate:.1f}%")
        
        print(f"\nAPI Calls:        {self.stats['api_calls']}")
        print(f"Estimated Cost:   ${self.stats['total_cost_estimate']:.2f}")
        print("="*60 + "\n")
    
    def save_conversation_history(self, filename: str = "conversation_history.json"):
        """Save conversation history to JSON file"""
        with open(filename, 'w') as f:
            json.dump(self.conversation_history, f, indent=2)
        print(f"💾 Saved conversation history to {filename}")


def main():
    """Main entry point"""
    # Get API key from environment
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ Error: ANTHROPIC_API_KEY environment variable not set!")
        print("Set it with: export ANTHROPIC_API_KEY='your-key-here'")
        return
    
    # Create monitor
    monitor = ClaudeScreenMonitor(
        api_key=api_key,
        fps=3,  # 3 frames per second
        enable_filtering=True  # Enable smart filtering
    )
    
    try:
        # Start monitoring
        monitor.start()
        
        # Keep running until Ctrl+C
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n⚠️  Interrupt received...")
    finally:
        monitor.stop()
        monitor.save_conversation_history()


if __name__ == "__main__":
    main()