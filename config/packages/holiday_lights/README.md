# Holiday Light Scenes Automation

Automated holiday lighting system for Home Assistant that displays themed scenes for Halloween, Christmas, Diwali, and Thanksgiving.

## Features

- 🎃 **Halloween** (Oct 31): Orange & purple spooky scenes
- 🎄 **Christmas** (Dec 1-31): Red, green & white festive scenes with dynamic mode
- 🪔 **Diwali** (Variable dates): Warm golden celebration lights
- 🦃 **Thanksgiving** (4th Thursday of Nov): Autumn colors
- 🌅 Automatic activation at sunset
- 🌄 Automatic deactivation with state restoration at sunrise
- ✨ WLED FairyTwinkle effect with holiday-specific colors
- 🏮 Coordinated Hue scenes for 12 outdoor lights

## Required Entities

### WLED Light
- `light.spaceship_earth` - Main WLED light with FairyTwinkle effect
- `number.spaceship_earth_intensity` - Effect intensity control
- `number.spaceship_earth_speed` - Effect speed control

### Philips Hue Lights (12 total)
- `light.hue_calla_bollard_1` through `light.hue_calla_bollard_5`
- `light.hue_outdoor_spot_1` through `light.hue_outdoor_spot_6`
- `light.garage_light_1`
- `light.garage_light_2`

**Note**: Hue colors are applied directly via scripts - no manual scene creation required!

### Input Helpers
- `input_datetime.diwali_start_date` - Diwali celebration start date
- `input_datetime.diwali_end_date` - Diwali celebration end date

### Integrations
- `sun.sun` - Sun integration for sunset/sunrise triggers

## Installation

1. **Copy package files** to your Home Assistant configuration:
   ```
   config/packages/holiday_lights/
   ├── automations.yaml
   ├── scripts.yaml
   └── input_datetime.yaml
   ```

2. **Enable packages** in `configuration.yaml`:
   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```

3. **Restart Home Assistant** to load the package

4. **Set Diwali dates** (annual update required):
   - Go to Settings → Devices & Services → Helpers
   - Update `Diwali Start Date` and `Diwali End Date`

**That's it!** No manual scene creation needed - colors are applied automatically via scripts.

## Configuration

### Adjusting Trigger Times

To start lights earlier or later, modify the `offset` in automations:

```yaml
triggers:
  - trigger: sun
    event: sunset
    offset: "-00:30:00"  # 30 minutes before sunset
```

### Customizing WLED Effect

Adjust intensity and speed in automations:

```yaml
- action: number.set_value
  target:
    entity_id: number.spaceship_earth_intensity
  data:
    value: 180  # Lower = more subtle (0-255)

- action: number.set_value
  target:
    entity_id: number.spaceship_earth_speed
  data:
    value: 120  # Lower = slower (0-255)
```

### Holiday Priority

If holidays overlap (e.g., Diwali on Halloween), priority order is:
1. Halloween (P1)
2. Diwali (P2)
3. Christmas (P3)
4. Thanksgiving (P4)

## Testing

### Manual Trigger

Test automations without waiting for sunset:

1. Go to Developer Tools → Services
2. Call `automation.trigger`:
   ```yaml
   target:
     entity_id: automation.holiday_lights_halloween_activate
   ```

### Verify Date Templates

Test date conditions in Developer Tools → Template:

```jinja2
# Halloween (should return true on Oct 31)
{{ now().month == 10 and now().day == 31 }}

# Christmas (should return true in December)
{{ now().month == 12 }}

# Diwali (should return true within date range)
{% set today = now().date() %}
{% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
{% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
{{ start.date() <= today <= end.date() }}
```

## Troubleshooting

### Lights Don't Activate

1. Check if today matches the holiday date
2. Verify sun is below horizon (`sun.sun` state: `below_horizon`)
3. Check all required entities are available
4. Review automation traces: Settings → Automations → Select automation → Traces

### WLED Effect Not Working

1. Verify WLED firmware version is 0.13.0+ (FairyTwinkle requires this)
2. Check effect name spelling is exact: `FairyTwinkle`
3. Verify `light.spaceship_earth` entity exists

### Hue Lights Not Responding

1. Verify all 12 Hue light entities exist and are available
2. Check Developer Tools → States for entity availability
3. Test script manually: `script.create_halloween_hue_scene`
4. Ensure Hue Bridge is connected and responsive

### State Not Restoring

1. Check saved scene entity exists: `states.scene.before_halloween_lights`
2. Verify sunset automation ran successfully (check traces)
3. Note: Scenes don't persist across HA restarts (acceptable behavior)

## Color Reference

### Halloween
- Orange: `[255, 165, 0]`
- Purple: `[128, 0, 128]`

### Christmas
- Red: `[255, 0, 0]`
- Green: `[0, 255, 0]`
- White: `[255, 255, 255]`

### Diwali
- Gold: `[255, 215, 0]`
- Amber: `[255, 191, 0]`
- Orange: `[255, 165, 0]`

### Thanksgiving
- Dark Orange: `[255, 140, 0]`
- Amber: `[255, 191, 0]`
- Brown: `[139, 69, 19]`

## Annual Maintenance

Before each year:
1. Update Diwali dates in input_datetime helpers
2. Verify Hue scenes still exist
3. Test each holiday automation before first use

## Support

For detailed setup instructions, see `specs/001-holiday-light-scenes/quickstart.md`

For technical details, see:
- `specs/001-holiday-light-scenes/spec.md` - Feature specification
- `specs/001-holiday-light-scenes/research.md` - Technical research
- `specs/001-holiday-light-scenes/data-model.md` - Entity definitions
- `specs/001-holiday-light-scenes/contracts/` - Automation contracts

## Version

- **Created**: 2025-11-03
- **Feature Branch**: `001-holiday-light-scenes`
- **Status**: Implementation complete
