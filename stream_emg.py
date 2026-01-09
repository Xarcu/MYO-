import time
import sys
from pyomyo import Myo

def get_myo_device():
    """
    Optional: If pyomyo's default connect() doesn't find the right one,
    you can use this to list or filter. However, pyomyo usually connects
    to the first Myo the BLED112 dongle sees.
    """
    print("Searching for Myo Armbands...")
    # The BLED112 dongle handles the low-level scanning.
    # We initialize the Myo object.
    m = Myo(mode=None)
    
    try:
        # m.connect() scans and connects to the first available Myo
        m.connect()
        print(f"Connected to Myo Armband!")
        return m
    except Exception as e:
        print(f"Connection failed: {e}")
        return None

# 1. Initialize and Connect (Generic)
m = get_myo_device()

if not m:
    print("No Myo found. Make sure the dongle is in and Myo is charged.")
    sys.exit()

time.sleep(1)

# 2. FORCE INTERNAL STATE
m.emg_mode = 2 
m.set_leds([0, 255, 0], [0, 255, 0]) # Green LED
m.vibrate(1)

def proc_emg(emg, moving):
    print(f"EMG SUCCESS: {emg}", end='\r')

m.add_emg_handler(proc_emg)

print("--- FORCING UNLOCK COMMANDS ---")

try:
    while True:
        # Command 1: Force Unlock (Bypasses Sync Gesture)
        m.write_attr(0x19, b'\x0a\x03\x01\x01\x01') 
        
        # Command 2: Start Filtered EMG
        m.write_attr(0x19, b'\x01\x03\x02\x01\x01')
        
        # Check for incoming bytes
        for _ in range(20): 
            m.run()
            if m.bt.ser.in_waiting > 0:
                # We found data!
                pass 
        
        time.sleep(0.5) 

except KeyboardInterrupt:
    print("\nStopping...")
    m.disconnect()