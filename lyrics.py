import time
import sys
import os

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_lyric_line(text, duration):
    """Display a single line of lyrics for a specified duration"""
    print(text)
    time.sleep(duration)

def karaoke_style_display(text, char_delay=0.15):
    """
    Display text character by character (karaoke style)
    char_delay: seconds between each character (default 0.15 = slow singing speed)
    """
    for char in text:
        print(char, end='', flush=True)
        time.sleep(char_delay)
    print()  # New line after complete text
    time.sleep(0.5)  # Pause after each line

def display_lyrics_from_file(filename, style='line', speed='normal'):
    """
    Read lyrics from a file and display them with timing
    
    File format (each line):
    timestamp|text
    Example: 0.5|First line of song
    
    Speed options:
    - 'very_slow': 0.25s per character (very slow singing)
    - 'slow': 0.15s per character (slow singing)
    - 'normal': 0.10s per character (normal singing)
    - 'fast': 0.05s per character (fast singing)
    """
    speed_map = {
        'very_slow': 0.25,
        'slow': 0.15,
        'normal': 0.10,
        'fast': 0.05
    }
    char_delay = speed_map.get(speed, 0.15)
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        clear_screen()
        print("Starting lyrics display...\n")
        time.sleep(1)
        
        previous_time = 0
        
        for line in lines:
            line = line.strip()
            if not line or '|' not in line:
                continue
            
            # Parse timestamp and text
            parts = line.split('|', 1)
            timestamp = float(parts[0])
            text = parts[1]
            
            # Wait for the appropriate time
            wait_time = timestamp - previous_time
            if wait_time > 0:
                time.sleep(wait_time)
            
            # Display the lyric line
            if style == 'karaoke':
                karaoke_style_display(text, char_delay)
            else:
                display_lyric_line(text, 0)
            
            previous_time = timestamp
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
    except ValueError:
        print("Error: Invalid file format. Use 'timestamp|text' format.")

def create_sample_lyrics_file():
    """Create a sample lyrics file for testing"""
    sample_lyrics = """0.0|Welcome to the lyrics display system
2.5|This is an example song
5.0|You can replace this with your own lyrics
7.5|Each line has a timestamp in seconds
10.0|Format: timestamp|lyric text
12.5|Enjoy your karaoke experience!
"""
    
    with open('sample_lyrics.txt', 'w', encoding='utf-8') as f:
        f.write(sample_lyrics)
    print("Created 'sample_lyrics.txt' - you can edit this file with your own lyrics!")

# Main execution
if __name__ == "__main__":
    print("=== Lyrics Subtitle Display System ===\n")
    print("Options:")
    print("1. Display lyrics (line by line - instant)")
    print("2. Display lyrics (karaoke style - slow character by character)")
    print("3. Create sample lyrics file")
    
    choice = input("\nEnter your choice (1-3): ")
    
    if choice == '3':
        create_sample_lyrics_file()
    elif choice in ['1', '2']:
        filename = input("Enter lyrics filename (or press Enter for 'sample_lyrics.txt'): ")
        if not filename:
            filename = 'sample_lyrics.txt'
        
        style = 'karaoke' if choice == '2' else 'line'
        
        # Ask for speed if karaoke mode
        speed = 'slow'
        if choice == '2':
            print("\nSpeed options:")
            print("1. Very Slow (like slow ballad)")
            print("2. Slow (default - good for most songs)")
            print("3. Normal (moderate speed)")
            print("4. Fast (quick songs)")
            speed_choice = input("Choose speed (1-4, or press Enter for Slow): ")
            
            speed_map = {
                '1': 'very_slow',
                '2': 'slow',
                '3': 'normal',
                '4': 'fast'
            }
            speed = speed_map.get(speed_choice, 'slow')
        
        print(f"\nDisplaying lyrics from '{filename}'...")
        time.sleep(2)
        display_lyrics_from_file(filename, style, speed)
    else:
        print("Invalid choice!")