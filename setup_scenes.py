#!/usr/bin/env python3
"""
One-time setup script to create dynamic holiday scenes in Philips Hue app.
Uses Philips Hue API v2 to create scenes with color palettes.

Requirements:
    pip install requests

Setup:
    1. Find your Hue Bridge IP address
    2. Generate an API key (app key) from your bridge
    3. Update BRIDGE_IP and API_KEY below
    4. Update ROOM_ID with your outdoor room/zone ID
    5. Run: python3 setup_hue_scenes.py

Documentation:
    - Hue API v2: https://developers.meethue.com/develop/hue-api-v2/
    - OpenHue Spec: https://github.com/openhue/openhue-api
"""

import requests
import json
import sys
from typing import Dict, List, Any

try:
    from secrets import BRIDGE_IP, API_KEY
except ImportError:
    print("\n⚠️  ERROR: secrets.py not found!")
    print("   Copy secrets.py.example to secrets.py and update with your credentials")
    sys.exit(1)

# ============================================================================
# CONFIGURATION
# ============================================================================

ROOM_ID = "e958e5d5-8759-4ccf-9dc9-ad56c7657e01"  # Outdoor Landscaping (13 lights)

# ============================================================================
# SCENE DEFINITIONS
# ============================================================================

SCENES = {
    "Halloween Outdoor": {
        "name": "Halloween Outdoor",
        "type": "dynamic_palette",
        "speed": 0.5,  # 0.0 (slow) to 1.0 (fast)
        "palette": {
            "colors": [
                {"xy": {"x": 0.6, "y": 0.38}},  # Orange
                {"xy": {"x": 0.27, "y": 0.15}},  # Purple
                {"xy": {"x": 0.65, "y": 0.35}},  # Deep Orange
                {"xy": {"x": 0.25, "y": 0.12}},  # Dark Purple
            ],
            "dimming": [
                {"brightness": 100.0},
                {"brightness": 80.0},
                {"brightness": 100.0},
                {"brightness": 70.0},
            ]
        }
    },
    "Christmas Outdoor": {
        "name": "Christmas Outdoor",
        "type": "dynamic_palette",
        "speed": 0.5,
        "palette": {
            "colors": [
                {"xy": {"x": 0.7, "y": 0.29}},  # Red
                {"xy": {"x": 0.17, "y": 0.7}},  # Green
                {"xy": {"x": 0.32, "y": 0.32}},  # White/Neutral
                {"xy": {"x": 0.68, "y": 0.31}},  # Bright Red
                {"xy": {"x": 0.15, "y": 0.65}},  # Deep Green
            ],
            "dimming": [
                {"brightness": 100.0},
                {"brightness": 100.0},
                {"brightness": 90.0},
                {"brightness": 100.0},
                {"brightness": 100.0},
            ]
        }
    },
    "Diwali Outdoor": {
        "name": "Diwali Outdoor",
        "type": "dynamic_palette",
        "speed": 0.4,  # Slightly slower for elegant effect
        "palette": {
            "colors": [
                {"xy": {"x": 0.55, "y": 0.42}},  # Gold
                {"xy": {"x": 0.58, "y": 0.39}},  # Amber
                {"xy": {"x": 0.61, "y": 0.37}},  # Orange
                {"xy": {"x": 0.52, "y": 0.44}},  # Warm Gold
                {"xy": {"x": 0.48, "y": 0.41}},  # Yellow
            ],
            "dimming": [
                {"brightness": 100.0},
                {"brightness": 90.0},
                {"brightness": 100.0},
                {"brightness": 95.0},
                {"brightness": 100.0},
            ]
        }
    },
    "Thanksgiving Outdoor": {
        "name": "Thanksgiving Outdoor",
        "type": "dynamic_palette",
        "speed": 0.45,
        "palette": {
            "colors": [
                {"xy": {"x": 0.61, "y": 0.37}},  # Dark Orange
                {"xy": {"x": 0.55, "y": 0.42}},  # Amber
                {"xy": {"x": 0.52, "y": 0.38}},  # Brown-ish
                {"xy": {"x": 0.58, "y": 0.39}},  # Warm Orange
            ],
            "dimming": [
                {"brightness": 100.0},
                {"brightness": 100.0},
                {"brightness": 85.0},
                {"brightness": 100.0},
            ]
        }
    }
}


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

class HueAPIClient:
    """Simple client for Hue API v2."""
    
    def __init__(self, bridge_ip: str, api_key: str):
        self.bridge_ip = bridge_ip
        self.api_key = api_key
        self.base_url = f"https://{bridge_ip}/clip/v2"
        self.headers = {
            "hue-application-key": api_key,
            "Content-Type": "application/json"
        }
    
    def get(self, endpoint: str) -> Dict[str, Any]:
        """Make GET request to Hue API."""
        url = f"{self.base_url}/{endpoint}"
        response = requests.get(url, headers=self.headers, verify=False)
        response.raise_for_status()
        return response.json()
    
    def post(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Make POST request to Hue API."""
        url = f"{self.base_url}/{endpoint}"
        response = requests.post(url, headers=self.headers, json=data, verify=False)
        if not response.ok:
            print(f"    DEBUG: Response Status: {response.status_code}")
            print(f"    DEBUG: Response Body: {response.text}")
        response.raise_for_status()
        return response.json()


def get_rooms(client: HueAPIClient):
    """List all available rooms/zones to help find the correct ID."""
    print("\n" + "="*70)
    print("AVAILABLE ROOMS/ZONES")
    print("="*70)
    
    try:
        result = client.get("resource/room")
        rooms = result.get("data", [])
        
        for room in rooms:
            metadata = room.get("metadata", {})
            print(f"\nRoom: {metadata.get('name', 'Unknown')}")
            print(f"  ID: {room.get('id', 'N/A')}")
            print(f"  Type: {room.get('type', 'N/A')}")
            children = room.get("children", [])
            print(f"  Lights: {len(children)}")
            
    except Exception as e:
        print(f"Error fetching rooms: {e}")
    
    print("\n" + "="*70 + "\n")


def create_dynamic_scene(client: HueAPIClient, scene_name: str, scene_config: dict) -> bool:
    """Create a dynamic palette scene."""
    print(f"\nCreating scene: {scene_name}")
    print(f"  Speed: {scene_config['speed']}")
    print(f"  Palette colors: {len(scene_config['palette']['colors'])}")
    
    try:
        # Get lights in the room by fetching devices and their light services
        room_result = client.get(f"resource/room/{ROOM_ID}")
        room_data = room_result.get("data", [{}])[0]
        children = room_data.get("children", [])
        
        # Get all devices in the room
        device_ids = [child["rid"] for child in children if child.get("rtype") == "device"]
        
        if not device_ids:
            print(f"  ✗ No devices found in room")
            return False
        
        print(f"  Found {len(device_ids)} devices in room")
        
        # Get light services from all devices
        light_ids = []
        for device_id in device_ids:
            try:
                device_result = client.get(f"resource/device/{device_id}")
                device_data = device_result.get("data", [{}])[0]
                services = device_data.get("services", [])
                
                # Find light services
                for service in services:
                    if service.get("rtype") == "light":
                        light_ids.append(service["rid"])
            except Exception as e:
                print(f"    Warning: Could not fetch device {device_id}: {e}")
                continue
        
        if not light_ids:
            print(f"  ✗ No lights found in devices")
            return False
        
        print(f"  Found {len(light_ids)} lights total")
        
        # Build palette colors with proper ColorPaletteGet structure
        # Each palette entry combines a color with its corresponding dimming value
        palette_colors = []
        for idx, color_data in enumerate(scene_config['palette']['colors']):
            dimming_data = scene_config['palette']['dimming'][idx]
            palette_colors.append({
                "color": {
                    "xy": color_data["xy"]
                },
                "dimming": {
                    "brightness": dimming_data["brightness"]
                }
            })
        
        # Build actions for each light - distribute palette colors across lights
        # Each light gets assigned a color from the palette as its starting state
        actions = []
        for i, light_id in enumerate(light_ids):
            # Cycle through palette colors to distribute them across lights
            palette_index = i % len(palette_colors)
            palette_color = palette_colors[palette_index]
            
            actions.append({
                "target": {
                    "rid": light_id,
                    "rtype": "light"
                },
                "action": {
                    "on": {"on": True},
                    "dimming": {
                        "brightness": palette_color["dimming"]["brightness"]
                    },
                    "color": {
                        "xy": palette_color["color"]["xy"]
                    }
                }
            })        # Create scene data with correct structure
        scene_data = {
            "type": "scene",
            "metadata": {
                "name": scene_name
            },
            "group": {
                "rid": ROOM_ID,
                "rtype": "room"
            },
            "actions": actions,
            "palette": {
                "color": palette_colors,
                "dimming": [],
                "color_temperature": []
            },
            "speed": scene_config['speed'],
            "auto_dynamic": True
        }
        
        # Create the scene
        result = client.post("resource/scene", scene_data)
        
        # Extract scene ID from response
        scene_id = "N/A"
        if "data" in result and len(result["data"]) > 0:
            scene_id = result["data"][0].get("rid", "N/A")
        
        print(f"  ✓ Created successfully! Scene ID: {scene_id}")
        return True
        
    except Exception as e:
        print(f"  ✗ Error creating scene: {e}")
        import traceback
        traceback.print_exc()
        return False


def scene_exists(client: HueAPIClient, scene_name: str) -> bool:
    """Check if a scene already exists."""
    try:
        result = client.get("resource/scene")
        scenes = result.get("data", [])
        
        for scene in scenes:
            metadata = scene.get("metadata", {})
            if metadata.get("name") == scene_name:
                return True
        return False
    except Exception as e:
        print(f"Error checking existing scenes: {e}")
        return False


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main execution function."""
    # Disable SSL warnings for self-signed certificates
    requests.packages.urllib3.disable_warnings()
    
    print("\n" + "="*70)
    print("PHILIPS HUE HOLIDAY SCENES SETUP")
    print("="*70)
    
    # Check if --list-rooms flag FIRST (before validating ROOM_ID)
    if "--list-rooms" in sys.argv:
        # Only validate bridge connection for listing rooms
        if BRIDGE_IP == "192.168.1.100" or API_KEY == "your-api-key-here":
            print("\n❌ ERROR: Please update BRIDGE_IP and API_KEY in the script!")
            print("\nTo get your API key:")
            print("  1. Press the link button on your Hue Bridge")
            print("  2. Run this command within 30 seconds:")
            print("     curl -k -X POST https://YOUR_BRIDGE_IP/api -d '{\"devicetype\":\"holiday_lights_setup\"}'")
            print("  3. Copy the 'username' value from the response - that's your API key")
            print("\nDocumentation: https://developers.meethue.com/develop/get-started-2/")
            sys.exit(1)
        
        client = HueAPIClient(BRIDGE_IP, API_KEY)
        try:
            client.get("resource/bridge")
            get_rooms(client)
            sys.exit(0)
        except Exception as e:
            print(f"✗ Connection failed: {e}")
            print("\nTroubleshooting:")
            print("  - Verify BRIDGE_IP is correct")
            print("  - Verify API_KEY is valid")
            print("  - Ensure bridge is on the same network")
            sys.exit(1)
    
    # Validate full configuration for scene creation
    if BRIDGE_IP == "192.168.1.100" or API_KEY == "your-api-key-here":
        print("\n❌ ERROR: Please update BRIDGE_IP and API_KEY in the script!")
        print("\nTo get your API key:")
        print("  1. Press the link button on your Hue Bridge")
        print("  2. Run this command within 30 seconds:")
        print("     curl -k -X POST https://YOUR_BRIDGE_IP/api -d '{\"devicetype\":\"holiday_lights_setup\"}'")
        print("  3. Copy the 'username' value from the response - that's your API key")
        print("\nDocumentation: https://developers.meethue.com/develop/get-started-2/")
        sys.exit(1)
    
    if ROOM_ID == "your-room-id":
        print("\n❌ ERROR: Please update ROOM_ID in the script!")
        print("\nRun this script with '--list-rooms' to see available rooms:")
        print("  python3 setup_scenes.py --list-rooms")
        sys.exit(1)
    
    # Initialize Hue API client
    print(f"\nConnecting to Hue Bridge at {BRIDGE_IP}...")
    client = HueAPIClient(BRIDGE_IP, API_KEY)
    
    try:
        # Test connection
        client.get("resource/bridge")
        print("✓ Connected successfully!")
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        print("\nTroubleshooting:")
        print("  - Verify BRIDGE_IP is correct")
        print("  - Verify API_KEY is valid")
        print("  - Ensure bridge is on the same network")
        sys.exit(1)
    
    # Create scenes
    print("\n" + "="*70)
    print("CREATING HOLIDAY SCENES")
    print("="*70)
    
    success_count = 0
    skip_count = 0
    
    for scene_name, scene_config in SCENES.items():
        # Check if scene already exists
        if scene_exists(client, scene_name):
            print(f"\n⚠ Scene '{scene_name}' already exists - skipping")
            skip_count += 1
            continue
        
        # Create the scene
        if create_dynamic_scene(client, scene_name, scene_config):
            success_count += 1
    
    # Summary
    print("\n" + "="*70)
    print("SETUP COMPLETE")
    print("="*70)
    print(f"✓ Created: {success_count} scenes")
    print(f"⚠ Skipped: {skip_count} scenes (already exist)")
    print(f"✗ Failed: {len(SCENES) - success_count - skip_count} scenes")
    
    if success_count > 0:
        print("\n✓ Holiday scenes are ready to use!")
        print("  Home Assistant will now activate them automatically")
        print("  The scenes will cycle through color palettes dynamically")
    
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    # Check for help flag
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        print("\nUsage:")
        print("  python3 setup_hue_scenes.py              # Create scenes")
        print("  python3 setup_hue_scenes.py --list-rooms # List available rooms")
        print("  python3 setup_hue_scenes.py --help       # Show this help")
        sys.exit(0)
    
    # Run main
    main()
