import time
from pyomyo import Myo

# 1. Initialize and Connect
m = Myo(mode=None)
m.connect()
time.sleep(1)

# 2. FORCE INTERNAL STATE
# We tell the library we are already synced and in mode 2
m.emg_mode = 2 
m.set_leds([0, 255, 0], [0, 255, 0]) # Green LED
m.vibrate(1)

def proc_emg(emg, moving):
    # If even one sample arrives, we will see it here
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
        for _ in range(20): # Run multiple times to clear buffer
            m.run()
            if m.bt.ser.in_waiting > 0:
                print(f"BYTES DETECTED: {m.bt.ser.in_waiting}", end='\r')
        
        time.sleep(0.5) # Re-send every half second

except KeyboardInterrupt:
    m.disconnect()