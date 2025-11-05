# Home Assistant Holiday Light Automation

Automated holiday lighting scenes for Home Assistant with dynamic Philips Hue color palettes. Automatically activates themed lighting at sunset and restores previous states at sunrise for Halloween, Christmas, Diwali, and Thanksgiving.

## Features

- 🎃 **Halloween** - Orange and purple dynamic palette (October 31st)
- 🎄 **Christmas** - Red, green, and white cycling colors (December 1-31)
- 🪔 **Diwali** - Gold, amber, and orange warm tones (configurable dates)
- 🦃 **Thanksgiving** - Autumn colors with dark orange and amber (4th Thursday of November)

### Smart Automation
- Triggers automatically at sunset on specified dates
- Saves current light state before applying holiday scenes
- Restores previous state at sunrise
- Works alongside existing sunset/sunrise automations
- Priority handling prevents holiday conflicts
- Includes WLED FairyTwinkle effect synchronization

## Hardware Requirements

- Home Assistant instance
- Philips Hue Bridge with outdoor lights
- WLED-compatible light (optional, for `light.spaceship_earth` effect)
- Minimum 12 Hue lights recommended (5 bollards + 6 spots + 2 garage lights)

## Installation

### 1. Create Dynamic Hue Scenes

First, create the holiday scenes in your Philips Hue Bridge:

```bash
# Clone the repository
git clone https://github.com/cheeragpatel/ha-light-automation.git
cd ha-light-automation

# Set up Python environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure your Hue Bridge credentials
cp secrets.py.example secrets.py
# Edit secrets.py with your Hue Bridge IP and API key

# Run the setup script to create scenes
python setup_scenes.py
```

The script will create four dynamic scenes in your Hue app:
- Halloween Outdoor
- Christmas Outdoor
- Diwali Outdoor
- Thanksgiving Outdoor

### 2. Deploy to Home Assistant

Copy the automation configuration to your Home Assistant instance:

```bash
# Copy files to Home Assistant (adjust path as needed)
scp -r config/packages/holiday_lights/ user@homeassistant.local:/config/packages/

# Or use the deployment script
./deploy.sh
```

### 3. Configure Home Assistant

Ensure your `configuration.yaml` includes the packages directory:

```yaml
homeassistant:
  packages: !include_dir_named packages
```

### 4. Set Up Diwali Dates

Create two `input_datetime` helpers in Home Assistant:

1. Go to **Settings** > **Devices & Services** > **Helpers**
2. Add **Date** helper: `input_datetime.diwali_start_date`
3. Add **Date** helper: `input_datetime.diwali_end_date`
4. Set appropriate dates each year

### 5. Restart Home Assistant

```bash
# Via SSH
ssh user@homeassistant.local "ha core restart"

# Or reload automations in Developer Tools > YAML
```

## Configuration

### Customize Light Entities

Edit `config/packages/holiday_lights/automations.yaml` and update the entity IDs to match your setup:

```yaml
snapshot_entities: >
  {{ expand('light.spaceship_earth',
            'light.hue_calla_outdoor_bollard_1',
            'light.hue_calla_outdoor_bollard_2',
            # ... add your light entity IDs
```

### Adjust Timing

Modify trigger offsets in automations.yaml:

```yaml
trigger:
  - platform: sun
    event: sunset
    offset: "00:00:00"  # Change to "-00:30:00" for 30min before sunset
```

### Customize Holiday Dates

Each automation has date conditions you can modify:

- **Halloween**: `now().month == 10 and now().day == 31`
- **Christmas**: `now().month == 12`
- **Diwali**: Uses `input_datetime` helpers (configurable each year)
- **Thanksgiving**: 4th Thursday of November (automatic calculation)

## Project Structure

```
ha-light-automation/
├── README.md                           # This file
├── requirements.txt                    # Python dependencies
├── secrets.py.example                  # Template for Hue credentials
├── setup_scenes.py                     # Script to create Hue scenes
├── config/
│   └── packages/
│       └── holiday_lights/
│           ├── automations.yaml        # Holiday automation logic
│           ├── scripts.yaml            # Helper scripts (optional)
│           ├── input_datetime.yaml     # Diwali date helpers
│           └── README.md               # Package documentation
└── specs/                              # Design documents and plans
```

## Troubleshooting

### Scenes Not Appearing in Hue App

1. Verify Bridge IP and API key in `secrets.py`
2. Check that `ROOM_ID` in `setup_scenes.py` matches your Hue room
3. Run `python setup_scenes.py` again

### Automations Not Triggering

1. Check automation is enabled in Home Assistant UI
2. Verify entity IDs match your lights
3. Check date conditions are met
4. Review logs in **Settings** > **System** > **Logs**

### Scenes Not Activating

1. Verify scene entity IDs exist: `scene.outdoor_landscaping_*_outdoor`
2. Check Home Assistant Hue integration is working
3. Test scene manually in Home Assistant UI

### WLED Effect Not Working

The WLED `FairyTwinkle` effect is optional. If you don't have a WLED device:

1. Remove or comment out the WLED-related steps in `automations.yaml`
2. Remove `light.spaceship_earth` from `snapshot_entities`

## How It Works

1. **At sunset** on a holiday date:
   - Saves current state of all outdoor lights
   - Activates WLED FairyTwinkle effect (if configured)
   - Applies dynamic Hue scene with color cycling

2. **At sunrise** the next day:
   - Restores lights to saved state (smooth 3s transition)
   - Cleans up temporary scene snapshot

3. **Priority system** ensures only one holiday activates if dates overlap

## API Reference

### Hue Scene Structure

Dynamic scenes created by `setup_scenes.py` use:

```python
{
    "type": "scene",
    "actions": [
        {
            "target": {"rid": "light_rid", "rtype": "light"},
            "action": {
                "on": {"on": True},
                "dimming": {"brightness": 100.0},
                "color": {"xy": {"x": 0.6, "y": 0.4}}
            }
        }
    ],
    "palette": {
        "color": [
            {"color": {"xy": {"x": 0.6, "y": 0.4}}},
            {"color": {"xy": {"x": 0.3, "y": 0.2}}}
        ]
    },
    "speed": 0.5
}
```

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Test changes with your Home Assistant instance
4. Submit a pull request

## License

MIT License - See LICENSE file for details

## Acknowledgments

- [Philips Hue API v2](https://developers.meethue.com/develop/hue-api-v2/)
- [Home Assistant](https://www.home-assistant.io/)
- [WLED](https://kno.wled.ge/)

## Support

For issues or questions:
- Open an issue on GitHub
- Check Home Assistant community forums
- Review the included documentation in `specs/`

---

**Note**: This project requires manual setup of Hue scenes via the Python script. The scenes cannot be created directly through Home Assistant due to API limitations.
