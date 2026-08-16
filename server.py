import asyncio
import websockets
import json
import random

# Global variables for our virtual rocket
parachute_deployed = "0"
mission_state = "ASCENT"
current_alt = 0.0
current_temp = 30.0
current_press = 1013.25
battery = 100.0

# Default Launch Location (Mandi coordinates)
current_lat = 31.5892
current_lng = 76.9182

async def telemetry_handler(websocket):
    print("🚀 Dashboard Connected! Two-way communication active...")
    
    async def listen_for_commands():
        global parachute_deployed, current_lat, current_lng
        try:
            async for message in websocket:
                if message == "DEPLOY_PARACHUTE":
                    print("⚠️ COMMAND RECEIVED: Deploying Parachute!")
                    parachute_deployed = "1"
                elif message.startswith("SET_LOCATION"):
                    # Catch the new coordinates from HTML
                    _, lat, lng = message.split(",")
                    current_lat = float(lat)
                    current_lng = float(lng)
                    
                    # Reset the mission so it launches again! ---
                    global current_alt, mission_state, battery
                    current_alt = 0.0
                    mission_state = "ASCENT"
                    parachute_deployed = "0"
                    battery = 100.0
                    
                    print(f"📍 New Launch Coordinates Locked: Lat {current_lat}, Lng {current_lng}")
        except:
            pass

    async def send_telemetry():
        global parachute_deployed, current_alt, current_temp, current_press, mission_state, current_lat, current_lng
        try:
            current_yaw = 0.0
            while True:
                # Physics Simulation
                # 1 & 2. Smoother Altitude & "LANDED" State
                if mission_state == "ASCENT":
                    current_alt += random.uniform(12, 15) # Smooth climb
                    if current_alt > 500:
                        mission_state = "DESCENT"
                        
                elif mission_state == "DESCENT":
                    if parachute_deployed == "1":
                        current_alt -= random.uniform(2, 4) # Smooth glide
                    else:
                        current_alt -= random.uniform(12, 16) # Freefall
                        
                    # Stop underground tunneling!
                    if current_alt <= 0:
                        current_alt = 0.0
                        mission_state = "LANDED"
                        
                elif mission_state == "LANDED":
                    current_alt = 0.0 # Stay safely on the ground
                
                # Real Physics Formulas (Tied directly to Altitude)
                current_temp = 25 - (current_alt * 0.0065)
                current_press = 1013 * (1 - (current_alt / 44330)) ** 5.255
                
                # 3. GPS movement - Drifting with the wind 
                if mission_state != "LANDED":
                    current_lat += 0.00003 + random.uniform(-0.000005, 0.000005)
                    current_lng += 0.00002 + random.uniform(-0.000005, 0.000005)
                
                # 4. Smooth Yaw & Orientation
                current_pitch = round(random.uniform(-2.0, 2.0), 1) 
                current_roll = round(random.uniform(-2.0, 2.0), 1)  
                # Yaw slowly rotates instead of snapping chaotically
                current_yaw = round((current_yaw + random.uniform(-2.0, 2.0)) % 360, 1)

                # 5. Smart Error Codes (Only trigger if something is actually wrong)
                noise = random.uniform(-1, 1)
                
                # d1: Parachute failure (Descent started, but chute not deployed, altitude dropping fast)
                d1 = "1" if (mission_state == "DESCENT" and parachute_deployed == "0" and current_alt > 0) else "0"
                # d2: Extreme altitude warning
                d2 = "1" if current_alt > 480 else "0" 
                d3 = "0"
                d4 = parachute_deployed
                
                current_error = f"{d1}{d2}{d3}{d4}"

                # Battery Drain Logic
                global battery
                if mission_state != "LANDED":
                    battery = max(0.0, battery - random.uniform(0.05, 0.15))
                
                data = {
                    "cont_alt": max(0.0, round(current_alt + noise, 2)),
                    "cont_temp": round(current_temp + (noise*0.1), 2),
                    "cont_press": round(current_press + (noise*0.5), 2),
                    "pay_alt": max(0.0, round(current_alt + noise - 1, 2)),
                    "pay_temp": round(current_temp + (noise*0.1), 2),
                    "battery": round(battery, 1), # Send Battery to HTML
                    "gps_lat": round(current_lat, 6),
                    "gps_lng": round(current_lng, 6),
                    "pitch": current_pitch,
                    "roll": current_roll,
                    "yaw": current_yaw,
                    "error_code": current_error
                }
                
                await websocket.send(json.dumps(data))
                await asyncio.sleep(1)
        except:
            pass

    await asyncio.gather(listen_for_commands(), send_telemetry())

async def main():
    print("📡 Starting Virtual Realistic CanSat Server...")
    async with websockets.serve(telemetry_handler, "localhost", 8766):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
    