# SIMPLE DATA GENERATOR FOR IDEA IGNITERS
print("=== IDEA IGNITERS DATA SIMULATOR ===")
print("Generating sensor data...")

import random

# Generate 10 readings
for i in range(1, 11):
    temp = random.randint(40, 130)  # Random temperature
    pressure = random.randint(20, 60)  # Random pressure
    vibration = random.randint(3, 12)  # Random vibration
    
    # Check for faults
    status = "NORMAL"
    if temp > 100:
        status = "WARNING"
    if temp > 120 or pressure > 50:
        status = "CRITICAL"
    
    print(f"Reading {i}: Temp={temp}°C, Pressure={pressure}psi, Vibration={vibration}mm/s -> {status}")

print("=== DATA GENERATION COMPLETE ===")
print("10 records created successfully!")
# ADD THIS TO EXISTING FILE - Just copy and paste at the end

print("\n" + "="*50)
print("📈 ADVANCED ANALYSIS")
print("="*50)

# Calculate statistics
import numpy as np
critical_count = sum(1 for status in fault_status_list if status == "CRITICAL")
warning_count = sum(1 for status in fault_status_list if status == "WARNING")

print(f"Total Readings: {len(fault_status_list)}")
print(f"Normal: {len(fault_status_list) - critical_count - warning_count}")
print(f"Warnings: {warning_count}")
print(f"Critical: {critical_count}")
print(f"Fault Detection Rate: {(critical_count+warning_count)/len(fault_status_list)*100:.1f}%")

# Save summary file
with open('project_summary.txt', 'w') as f:
    f.write("IDEA IGNITERS PROJECT SUMMARY\n")
    f.write("="*30 + "\n")
    f.write(f"Team: Phalguni & Rohan\n")
    f.write(f"Total Data Points: {len(fault_status_list)}\n")
    f.write(f"Faults Detected: {critical_count + warning_count}\n")
    f.write("Project ready for hackathon submission!\n")

print("\n✅ Project summary saved to 'project_summary.txt'")