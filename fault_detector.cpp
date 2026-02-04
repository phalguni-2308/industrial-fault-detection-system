#include <iostream>
using namespace std;

int main() {
    cout << "=== IDEA IGNITERS FAULT DETECTOR ===" << endl;
    cout << "Team: Phalguni & Rohan" << endl;
    cout << "------------------------------------" << endl;
    
    // Simulate sensor values
    float sensor1 = 45.5;  // Temperature
    float sensor2 = 30.2;  // Pressure
    float sensor3 = 5.1;   // Vibration
    
    cout << "Sensor 1 (Temperature): " << sensor1 << endl;
    cout << "Sensor 2 (Pressure): " << sensor2 << endl;
    cout << "Sensor 3 (Vibration): " << sensor3 << endl;
    cout << "------------------------------------" << endl;
    
    // Simple fault detection
    string fault_status = "NORMAL";
    
    if (sensor1 > 100) {
        fault_status = "WARNING: Temperature too high!";
    }
    if (sensor2 > 50) {
        fault_status = "WARNING: Pressure too high!";
    }
    if (sensor3 > 10) {
        fault_status = "WARNING: Vibration too high!";
    }
    if (sensor1 > 120 && sensor2 > 40) {
        fault_status = "CRITICAL: Multiple sensors failing!";
    }
    
    cout << "Fault Status: " << fault_status << endl;
    cout << "------------------------------------" << endl;
    cout << "Detection complete!" << endl;
    
    return 0;
}