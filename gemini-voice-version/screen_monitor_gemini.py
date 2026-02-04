# screen_monitor_gemini.py
"""
Gemini 2.0 Flash Screen Monitor with Voice Activation
Voice command: "Let's go live with screen" to start monitoring
"""

import os
import time
import json
import base64
import hashlib
from io import BytesIO
from datetime import datetime
from typing import Optional, Dict, List, Tuple
from dataclasses import dataclass
from collections import deque

import google.generativeai as genai
from PIL import Image, ImageChops, ImageGrab
import numpy as np
from pynput import mouse, keyboard
import pytesseract
import threading
import queue
import speech_recognition as sr


@dataclass
class FrameMetadata:
    """Metadata for each captured frame"""
    timestamp: float
    frame_hash: str
    user_activity_score: float
    text_changed: bool
    significant_visual_change: bool
    should_send: bool


class VoiceActivation:
    """Voice activation system for screen monitoring"""
    
    def __init__(self, activation_phrase: str = "let's go live with screen"):
        self.activation_phrase = activation_phrase.lower()
        self.deactivation_phrase = "stop screen monitoring"
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = False
        self.monitoring_active = False
        self.listener_thread = None
        
        # Adjust for ambient noise
        print("🎤 Calibrating microphone for ambient noise...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        print("✅ Microphone calibrated")
    
    def _listen_loop(self):
        """Background thread: Listen for voice commands"""
        print(f"🎤 Voice activation ready!")
        print(f"   Say: '{self.activation_phrase}' to start")
        print(f"   Say: '{self.deactivation_phrase}' to stop")
        
        while self.is_listening:
            try:
                with self.microphone as source:
                    # Listen for audio
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                    
                try:
                    # Recognize speech
                    text = self.recognizer.recognize_google(audio).lower()
                    print(f"🎤 Heard: '{text}'")
                    
                    # Check for activation
                    if self.activation_phrase in text and not self.monitoring_active:
                        print(f"\n✅ ACTIVATION DETECTED: '{self.activation_phrase}'")
                        self.monitoring_active = True
                    
                    # Check for deactivation
                    elif self.deactivation_phrase in text and self.monitoring_active:
                        print(f"\n🛑 DEACTIVATION DETECTED: '{self.deactivation_phrase}'")
                        self.monitoring_active = False
                        
                except sr.UnknownValueError:
                    # Could not understand audio
                    pass
                except sr.RequestError as e:
                    print(f"⚠️  Speech recognition error: {e}")
                    time.sleep(1)
                    
            except sr.WaitTimeoutError:
                # Timeout waiting for speech
                continue
            except Exception as e:
                print(f"❌ Voice activation error: {e}")
                time.sleep(1)
    
    def start_listening(self):
        """Start the voice activation listener"""
        if self.is_listening:
            return
        
        self.is_listening = True
        self.listener_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listener_thread.start()
    
    def stop_listening(self):
        """Stop the voice activation listener"""
        self.is_listening = False
        if self.listener_thread:
            self.listener_thread.join(timeout=2)
    
    def is_monitoring_active(self) -> bool:
        """Check if monitoring is currently active"""
        return self.monitoring_active


class ActivityTracker:
    """Tracks user activity (mouse, keyboard) to determine engagement"""
    
    def __init__(self, window_seconds: int = 10):
        self.window_seconds = window_seconds
        self.mouse_events = deque(maxlen=100)
        self.keyboard_events = deque(maxlen=100)
        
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
        """Calculate activity score based on recent user interactions"""
        current_time = time.time()
        cutoff_time = current_time - self.window_seconds
        
        recent_mouse = sum(1 for event in self.mouse_events if event[1] > cutoff_time)
        recent_keys = sum(1 for event in self.keyboard_events if event[1] > cutoff_time)
        
        mouse_score = min(recent_mouse / 50.0, 1.0)
        key_score = min(recent_keys / 100.0, 1.0)
        
        return (0.3 * mouse_score) + (0.7 * key_score)
    
    def is_idle(self, threshold_seconds: int = 30) -> bool:
        """Check if user has been idle"""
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
    """Smart filtering to determine which frames should be sent"""
    
    def __init__(self, similarity_threshold: float = 0.95):
        self.similarity_threshold = similarity_threshold
        self.last_frame_hash = None
        self.last_ocr_text = ""
        self.last_significant_frame_time = time.time()
        self.frame_history = deque(maxlen=10)
        
    def compute_frame_hash(self, image: Image.Image) -> str:
        """Compute perceptual hash of frame"""
        small_img = image.resize((8, 8), Image.Resampling.LANCZOS).convert('L')
        pixels = np.array(small_img).flatten()
        avg = pixels.mean()
        diff = pixels > avg
        return hashlib.md5(diff.tobytes()).hexdigest()
    
    def compute_image_similarity(self, img1: Image.Image, img2: Image.Image) -> float:
        """Compute similarity between two images"""
        size = (100, 100)
        img1_small = img1.resize(size)
        img2_small = img2.resize(size)
        
        diff = ImageChops.difference(img1_small, img2_small)
        diff_array = np.array(diff)
        
        max_diff = 255 * size[0] * size[1] * 3
        actual_diff = diff_array.sum()
        similarity = 1.0 - (actual_diff / max_diff)
        
        return similarity
    
    def extract_text_from_frame(self, image: Image.Image) -> str:
        """Extract text using OCR"""
        try:
            text = pytesseract.image_to_string(image, config='--psm 6')
            return text.strip()
        except Exception:
            return ""
    
    def detect_significant_changes(
        self, 
        current_frame: Image.Image,
        activity_score: float
    ) -> Tuple[bool, Dict]:
        """Determine if current frame represents a significant change"""
        current_time = time.time()
        frame_hash = self.compute_frame_hash(current_frame)
        
        visual_change = False
        text_change = False
        time_based_send = False
        activity_based_send = False
        
        # Quick hash check
        if frame_hash == self.last_frame_hash:
            return False, {'reason': 'identical_hash'}
        
        # Visual similarity check
        if self.frame_history:
            last_frame = self.frame_history[-1]['image']
            similarity = self.compute_image_similarity(current_frame, last_frame)
            visual_change = similarity <= self.similarity_threshold
        else:
            visual_change = True
        
        # OCR text change detection
        if visual_change or activity_score > 0.5:
            current_text = self.extract_text_from_frame(current_frame)
            current_words = set(current_text.split())
            last_words = set(self.last_ocr_text.split())
            
            if current_words and last_words:
                intersection = len(current_words & last_words)
                union = len(current_words | last_words)
                text_similarity = intersection / union if union > 0 else 0
                text_change = text_similarity < 0.7
            else:
                text_change = bool(current_words)
            
            self.last_ocr_text = current_text
        
        # Time-based sending
        time_since_last = current_time - self.last_significant_frame_time
        if time_since_last > 60 and activity_score > 0.3:
            time_based_send = True
        
        # Activity-based sending
        if activity_score > 0.8:
            activity_based_send = True
        
        should_send = visual_change or text_change or time_based_send or activity_based_send
        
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


class GeminiScreenMonitor:
    """Main orchestrator for screen monitoring with Gemini"""
    
    def __init__(
        self, 
        api_key: str,
        fps: int = 3,
        enable_filtering: bool = True,
        voice_activation: bool = True
    ):
        # Configure Gemini
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        self.fps = fps
        self.frame_interval = 1.0 / fps
        self.enable_filtering = enable_filtering
        self.voice_activation_enabled = voice_activation
        
        # Components
        self.activity_tracker = ActivityTracker()
        self.frame_filter = IntelligentFrameFilter()
        if voice_activation:
            self.voice_activator = VoiceActivation()
        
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
        screenshot = screenshot.resize((1280, 720), Image.Resampling.LANCZOS)
        return screenshot
    
    def _capture_loop(self):
        """Background thread: Capture frames at specified FPS"""
        print(f"🎥 Screen capture ready at {self.fps} fps...")
        
        while self.running:
            start_time = time.time()
            
            try:
                # Check if monitoring is active (voice or manual)
                if self.voice_activation_enabled:
                    is_active = self.voice_activator.is_monitoring_active()
                else:
                    is_active = True
                
                if not is_active:
                    time.sleep(0.5)
                    continue
                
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
        """Background thread: Process frames and send to Gemini"""
        print("🤖 Gemini processing loop ready...")
        
        while self.running:
            try:
                frame_data = self.frame_queue.get(timeout=1)
                self._send_to_gemini(frame_data)
                
            except queue.Empty:
                continue
            except Exception as e:
                print(f"❌ Processing error: {e}")
    
    def _send_to_gemini(self, frame_data: Dict):
        """Send frame to Gemini API with context"""
        try:
            frame = frame_data['frame']
            timestamp = frame_data['timestamp']
            metadata = frame_data['metadata']
            activity_score = frame_data['activity_score']
            
            # Build prompt
            prompt = f"""Analyze this screen capture and provide brief insights:

Timestamp: {timestamp}
User Activity Level: {activity_score:.2f}
Change Detected: {metadata.get('visual_change', False) or metadata.get('text_change', False)}

What is the user working on? Any suggestions or observations?
Keep response concise (2-3 sentences)."""
            
            # Send to Gemini
            response = self.model.generate_content([prompt, frame])
            
            # Update stats
            self.stats['api_calls'] += 1
            
            # Estimate cost (Gemini 2.0 Flash pricing)
            # Input: $0.075 per million tokens (~800 tokens per image)
            # Output: $0.30 per million tokens (~100 tokens)
            input_cost = (800 / 1_000_000) * 0.075
            output_cost = (100 / 1_000_000) * 0.30
            self.stats['total_cost_estimate'] += (input_cost + output_cost)
            
            # Extract response
            gemini_response = response.text
            
            # Store in conversation history
            self.conversation_history.append({
                'timestamp': timestamp,
                'metadata': metadata,
                'gemini_response': gemini_response
            })
            
            # Print response
            print(f"\n{'='*60}")
            print(f"⏰ {timestamp}")
            print(f"🤖 Gemini: {gemini_response}")
            print(f"📊 Activity: {activity_score:.2f} | Reason: {metadata}")
            print(f"{'='*60}\n")
            
        except Exception as e:
            print(f"❌ Gemini API error: {e}")
    
    def start(self):
        """Start the screen monitoring system"""
        if self.running:
            print("⚠️  Monitor already running!")
            return
        
        self.running = True
        
        # Start voice activation if enabled
        if self.voice_activation_enabled:
            self.voice_activator.start_listening()
        
        # Start capture thread
        self.capture_thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.capture_thread.start()
        
        # Start processing thread
        self.processing_thread = threading.Thread(target=self._processing_loop, daemon=True)
        self.processing_thread.start()
        
        print("\n✅ Gemini Screen Monitor started!")
        print(f"📸 Capturing at {self.fps} fps")
        print(f"🎯 Filtering: {'Enabled' if self.enable_filtering else 'Disabled'}")
        if self.voice_activation_enabled:
            print(f"🎤 Voice Activation: Enabled")
            print(f"   Say 'Let's go live with screen' to start monitoring")
            print(f"   Say 'Stop screen monitoring' to pause")
        print("\nPress Ctrl+C to stop...\n")
    
    def stop(self):
        """Stop the monitoring system"""
        print("\n🛑 Stopping screen monitor...")
        self.running = False
        
        # Stop voice activation
        if self.voice_activation_enabled:
            self.voice_activator.stop_listening()
        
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
    
    def save_conversation_history(self, filename: str = "gemini_conversation_history.json"):
        """Save conversation history to JSON file"""
        with open(filename, 'w') as f:
            json.dump(self.conversation_history, f, indent=2)
        print(f"💾 Saved conversation history to {filename}")


def main():
    """Main entry point"""
    # Get API key from environment
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ Error: GOOGLE_API_KEY environment variable not set!")
        print("Set it with: $env:GOOGLE_API_KEY='your-key-here'")
        print("Get your key from: https://makersuite.google.com/app/apikey")
        return
    
    # Create monitor with voice activation
    monitor = GeminiScreenMonitor(
        api_key=api_key,
        fps=3,
        enable_filtering=True,
        voice_activation=True  # Enable voice control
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
