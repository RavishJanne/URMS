import serial
import matplotlib.pyplot as plt
import numpy as np

# --- CONFIGURATION ---
# IMPORTANT: Change this to match your microcontroller's port (e.g., 'COM3' on Windows or '/dev/ttyUSB0' on Linux)
SERIAL_PORT = 'COM4'
BAUD_RATE = 115200
MAX_DISTANCE = 40  # Maximum range in cm to display

# Initialize Serial Connection
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
except Exception as e:
    print(f"Error opening serial port: {e}")
    exit()

# Setup the Polar Plot
plt.ion() # Interactive mode on
fig = plt.figure(facecolor='black')
ax = fig.add_subplot(111, polar=True, facecolor='black')

# Styling the radar grid
ax.tick_params(axis='both', colors='green')
ax.grid(color='green', alpha=0.5)
ax.set_ylim(0, MAX_DISTANCE)
ax.set_thetamin(0)
ax.set_thetamax(180)

# Initialize arrays to hold radar data
angles = np.radians(np.arange(0, 181, 1))
distances = np.full(181, MAX_DISTANCE)

# Create the plot line
line, = ax.plot(angles, distances, color='red', marker='o', markersize=3, linestyle='None')

print("Radar Mapping Started. Press Ctrl+C to exit.")

try:
    while True:
        if ser.in_waiting > 0:
            # Read and decode the serial data
            data_str = ser.readline().decode('utf-8').strip()
            
            if "," in data_str:
                try:
                    angle_deg, dist = map(int, data_str.split(","))
                    
                    # Ensure data is within bounds
                    if 0 <= angle_deg <= 180:
                        angle_rad = np.radians(angle_deg)
                        
                        # Update the distance array
                        distances[angle_deg] = dist
                        
                        # Apply a simple fading effect to old data (optional)
                        # distances = np.where(distances < MAX_DISTANCE, distances + 0.5, MAX_DISTANCE)
                        distances[distances > MAX_DISTANCE] = MAX_DISTANCE
                        
                        # Update the plot
                        line.set_ydata(distances)
                        fig.canvas.draw()
                        fig.canvas.flush_events()
                        
                except ValueError:
                    pass # Ignore malformed serial strings
except KeyboardInterrupt:
    print("Stopping Radar...")
finally:
    ser.close()
    plt.close()