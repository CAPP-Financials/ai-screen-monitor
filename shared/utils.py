# utils.py
"""
Utility functions for Claude Screen Monitor
"""

import platform
import subprocess
from typing import Optional


def get_active_window_title() -> Optional[str]:
    """Get the title of the currently active window"""
    system = platform.system()
    
    try:
        if system == "Darwin":  # macOS
            script = 'tell application "System Events" to get name of first application process whose frontmost is true'
            result = subprocess.run(
                ['osascript', '-e', script],
                capture_output=True,
                text=True
            )
            return result.stdout.strip()
            
        elif system == "Windows":
            import win32gui
            window = win32gui.GetForegroundWindow()
            return win32gui.GetWindowText(window)
            
        elif system == "Linux":
            result = subprocess.run(
                ['xdotool', 'getactivewindow', 'getwindowname'],
                capture_output=True,
                text=True
            )
            return result.stdout.strip()
            
    except Exception as e:
        print(f"Could not get active window: {e}")
        return None


def estimate_monthly_cost(frames_per_day: int, filtering_rate: float = 0.95) -> dict:
    """
    Estimate monthly cost based on usage
    
    Args:
        frames_per_day: Number of frames sent per day
        filtering_rate: Percentage of frames filtered out (0.0 to 1.0)
    
    Returns:
        Dictionary with cost breakdown
    """
    from config import Config
    
    # Calculate actual frames sent after filtering
    actual_frames = int(frames_per_day * (1 - filtering_rate))
    frames_per_month = actual_frames * 22  # 22 working days
    
    # Calculate token usage
    input_tokens = frames_per_month * Config.TOKENS_PER_IMAGE
    output_tokens = frames_per_month * Config.TOKENS_PER_RESPONSE
    
    # Calculate costs
    input_cost = (input_tokens / 1_000_000) * Config.CLAUDE_INPUT_COST
    output_cost = (output_tokens / 1_000_000) * Config.CLAUDE_OUTPUT_COST
    total_cost = input_cost + output_cost
    
    return {
        'frames_per_day': frames_per_day,
        'actual_frames_per_day': actual_frames,
        'filtering_rate': f"{filtering_rate * 100:.1f}%",
        'frames_per_month': frames_per_month,
        'input_tokens_millions': input_tokens / 1_000_000,
        'output_tokens_millions': output_tokens / 1_000_000,
        'input_cost': input_cost,
        'output_cost': output_cost,
        'total_monthly_cost': total_cost
    }


if __name__ == "__main__":
    # Test cost estimation
    print("\n📊 Cost Estimation Test\n")
    
    # 3 fps * 8 hours * 3600 seconds = 86,400 frames/day
    result = estimate_monthly_cost(frames_per_day=86400, filtering_rate=0.95)
    
    print(f"Frames captured/day: {result['frames_per_day']:,}")
    print(f"Frames sent/day: {result['actual_frames_per_day']:,}")
    print(f"Filtering rate: {result['filtering_rate']}")
    print(f"\nMonthly frames: {result['frames_per_month']:,}")
    print(f"Input tokens: {result['input_tokens_millions']:.2f}M")
    print(f"Output tokens: {result['output_tokens_millions']:.2f}M")
    print(f"\n💰 Monthly Cost: ${result['total_monthly_cost']:.2f}")