# Quickstart Guide: Holiday Light Scenes Automation

**Feature**: Holiday Light Scenes Automation  
**Branch**: `001-holiday-light-scenes`  
**Date**: 2025-11-03

---

## Overview

This guide will help you set up automated holiday lighting scenes for Halloween, Christmas, Diwali, and Thanksgiving using Home Assistant, Philips Hue, and WLED lights.

**What You'll Get**:
- 🎃 Halloween: Orange & purple spooky scenes (October 31st)
- 🎄 Christmas: Red, green & white festive scenes (December 1-31)
- 🪔 Diwali: Warm golden celebration lights (variable dates)
- 🦃 Thanksgiving: Autumn colors (4th Thursday of November)
- 🌅 Automatic activation at sunset, restoration at sunrise
- ✨ WLED FairyTwinkle effect on Spaceship Earth light
- 🏮 Coordinated Hue scenes on 12 outdoor lights

**Time to Complete**: 30-45 minutes

---

## Prerequisites

### Required Hardware
- ✅ Home Assistant server (OS/Supervised/Container/Core)
- ✅ Philips Hue Bridge V2 (with 12+ outdoor lights configured)
- ✅ WLED-controlled light (Spaceship Earth)
- ✅ All lights connected and working

### Required Integrations
- ✅ Philips Hue integration (configured)
- ✅ WLED integration (configured)
- ✅ Sun integration (auto-configured in HA)

### Light Entities Needed
```
WLED:
  - light.spaceship_earth

Philips Hue (12 lights):
  - light.hue_calla_bollard_1 through light.hue_calla_bollard_5
  - light.hue_outdoor_spot_1 through light.hue_outdoor_spot_6
  - light.garage_light_1
  - light.garage_light_2
```

### Software Versions
- Home Assistant Core: 2024.1 or later
- WLED Firmware: 0.13.0 or later (for FairyTwinkle effect)
- Hue Bridge: V2 firmware

---

## Step 1: Create Hue Scenes (10 minutes)

Holiday scenes must be created in the Philips Hue mobile app before automation can use them.

### Using Hue Mobile App

1. **Open Hue app** on your phone
2. **Navigate to your outdoor room/zone** containing the 12 lights
3. **For each holiday, create a scene**:

#### Halloween Scene
- **Name**: `Halloween Outdoor`
- **Colors**:
  - Calla bollards: Alternate orange ([255, 165, 0]) and purple ([128, 0, 128])
  - Outdoor spots: Mix of orange and purple
  - Garage lights: Purple
- **Brightness**: 100%
- **Save** the scene

#### Christmas Scene
- **Name**: `Christmas Outdoor`
- **Colors**:
  - Calla bollards: Red ([255, 0, 0])
  - Outdoor spots: Alternate green ([0, 255, 0]) and white ([255, 255, 255])
  - Garage lights: Red
- **Brightness**: 100%
- **Enable Dynamic**: Yes (for color cycling)
- **Save** the scene

#### Diwali Scene
- **Name**: `Diwali Outdoor`
- **Colors**:
  - All lights: Warm golden ([255, 215, 0]), amber ([255, 191, 0]), and orange ([255, 165, 0])
  - Create warm, festive mix
- **Brightness**: 100%
- **Save** the scene

#### Thanksgiving Scene
- **Name**: `Thanksgiving Outdoor`
- **Colors**:
  - All lights: Autumn colors - dark orange ([255, 140, 0]), amber ([255, 191, 0]), brown tones
- **Brightness**: 100%
- **Save** the scene

### Verify Scenes in Home Assistant

1. Go to **Settings** → **Devices & Services** → **Philips Hue**
2. Check that these scene entities exist:
   - `scene.halloween_outdoor`
   - `scene.christmas_outdoor`
   - `scene.diwali_outdoor`
   - `scene.thanksgiving_outdoor`

If missing, restart Home Assistant to import new scenes.

---

## Step 2: Configure WLED (5 minutes)

Verify your WLED device has the FairyTwinkle effect available.

### Check WLED Firmware

1. Open WLED web interface (usually `http://spaceship-earth.local`)
2. Go to **Config** → **Info**
3. Verify firmware version is **0.13.0 or later**
4. If older, update firmware from WLED website

### Test FairyTwinkle Effect

1. In WLED interface, go to **Effects**
2. Find and select **FairyTwinkle**
3. Set a test color (orange: `#FFA500`)
4. Verify lights twinkle correctly
5. Return to normal state

### Verify Home Assistant Entities

Check these entities exist:
- `light.spaceship_earth`
- `number.spaceship_earth_intensity`
- `number.spaceship_earth_speed`

---

## Step 3: Create Input Helpers for Diwali (3 minutes)

Diwali dates change annually, so we use input helpers to track them.

### Create Date Helpers

1. Go to **Settings** → **Devices & Services** → **Helpers**
2. Click **+ CREATE HELPER** → **Date**
3. **Create first helper**:
   - Name: `Diwali Start Date`
   - Icon: `mdi:calendar-star`
   - Click **CREATE**
4. **Create second helper**:
   - Name: `Diwali End Date`
   - Icon: `mdi:calendar-star`
   - Click **CREATE**

### Set Diwali Dates for Current Year

1. Find the two helpers you just created
2. Set dates for Diwali 2025:
   - **Diwali Start Date**: November 1, 2025
   - **Diwali End Date**: November 5, 2025
3. **Note**: Update these annually or use calendar integration

---

## Step 4: Install Automation Files (10-15 minutes)

### Option A: Using Packages (Recommended)

1. **Enable packages in configuration.yaml**:
   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```

2. **Create package directory**:
   ```bash
   mkdir -p /config/packages/holiday_lights
   ```

3. **Copy automation files**:
   - Copy `automations.yaml` to `/config/packages/holiday_lights/`
   - Copy `scripts.yaml` to `/config/packages/holiday_lights/`

4. **Check configuration**:
   - Go to **Developer Tools** → **YAML**
   - Click **CHECK CONFIGURATION**
   - Fix any errors reported

5. **Reload automations**:
   - Click **RESTART** or **AUTOMATIONS** reload button

### Option B: Using Automations UI

1. Go to **Settings** → **Automations & Scenes**
2. Click **+ CREATE AUTOMATION** → **Skip** (to start from scratch)
3. Switch to **YAML mode** (⋮ menu → Edit in YAML)
4. Paste automation YAML from files
5. Save and repeat for each holiday

---

## Step 5: Test Each Holiday (10 minutes)

Test automations before waiting for actual sunset/holidays.

### Test Halloween

1. **Go to Developer Tools** → **Services**
2. **Call service**: `automation.trigger`
   ```yaml
   target:
     entity_id: automation.holiday_lights_halloween_activate
   ```
3. **Verify**:
   - Spaceship Earth turns orange with FairyTwinkle effect
   - All Hue outdoor lights show Halloween colors
4. **Test deactivation**:
   ```yaml
   target:
     entity_id: automation.holiday_lights_halloween_deactivate
   ```
5. **Verify**: Lights return to previous state

### Test Christmas, Diwali, Thanksgiving

Repeat the same process for each holiday automation.

### Test Sun Triggers

1. **Temporarily modify automation**:
   ```yaml
   triggers:
     - trigger: sun
       event: sunset
       offset: "-06:00:00"  # 6 hours before actual sunset
   ```
2. **Wait for trigger** (or manually trigger)
3. **Verify** lights activate correctly
4. **Restore** offset to `"00:00:00"`

---

## Step 6: Verify Date Logic (5 minutes)

### Test Date Templates

1. Go to **Developer Tools** → **Template**
2. **Test Halloween template**:
   ```jinja
   {{ now().month == 10 and now().day == 31 }}
   ```
   Should return `true` on October 31st, `false` otherwise

3. **Test Christmas template**:
   ```jinja
   {{ now().month == 12 }}
   ```
   Should return `true` in December

4. **Test Diwali template**:
   ```jinja
   {% set today = now().date() %}
   {% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
   {% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
   {{ start.date() <= today <= end.date() }}
   ```
   Should return `true` during Diwali dates

5. **Test Thanksgiving template** (complex):
   ```jinja
   {% set day = now().day %}
   {% set weekday = now().weekday() %}
   {% if now().month == 11 and weekday == 3 %}
     {% set thursday_count = ((day - 1) // 7) + 1 %}
     {{ thursday_count == 4 }}
   {% else %}
     {{ false }}
   {% endif %}
   ```
   Should return `true` on 4th Thursday of November

---

## Usage

### Daily Operation

**No manual intervention needed!**

- **Every evening**: Automations check date and activate holiday scenes at sunset
- **Every morning**: Lights restore to previous state at sunrise
- **Throughout day**: Lights operate normally with your other automations

### Manual Control

**To manually activate a holiday scene**:
1. Go to **Developer Tools** → **Services**
2. Call `scene.turn_on` with holiday scene:
   ```yaml
   target:
     entity_id: scene.halloween_outdoor
   ```

**To manually override during holiday**:
- Just change lights normally through HA or Hue app
- Automation will still restore state at sunrise

**To disable holiday automation temporarily**:
1. Go to **Settings** → **Automations & Scenes**
2. Find holiday automation
3. Toggle **OFF**

---

## Annual Maintenance

### Before Each Year

**Update Diwali Dates** (5 minutes):
1. Look up Diwali dates for the new year
2. Go to **Settings** → **Devices & Services** → **Helpers**
3. Update `input_datetime.diwali_start_date` and `input_datetime.diwali_end_date`

**Verify Scenes Still Exist** (2 minutes):
1. Check that Hue scenes are still available
2. Retest each scene manually in Hue app
3. Update colors if desired

**Test Before First Holiday** (5 minutes):
1. Manually trigger Halloween automation (before October 31st)
2. Verify all lights work correctly
3. Check state restoration works

---

## Troubleshooting

### Lights Don't Activate at Sunset

**Check**:
1. Is today actually the holiday date?
   - Use Developer Tools → Template to test date conditions
2. Is sun actually below horizon?
   - Check `sun.sun` state should be `below_horizon`
3. Are lights available?
   - Check each light's state (should not be `unavailable`)
4. Check automation trace:
   - Go to automation → ⋮ → **Traces** → View latest run

### Spaceship Earth Wrong Effect

**Check**:
1. WLED firmware version (needs 0.13.0+)
2. Effect name spelling: `FairyTwinkle` (case-sensitive)
3. WLED entity: `light.spaceship_earth` exists
4. Check Home Assistant logs for errors

### Hue Scene Not Found

**Check**:
1. Scene exists in Hue app
2. Scene name matches exactly (case-sensitive)
3. Home Assistant has imported scene (restart HA if needed)
4. Scene entity ID format: `scene.halloween_outdoor`

### State Not Restoring at Sunrise

**Check**:
1. Saved scene entity exists: `states.scene.before_halloween_lights`
2. Automation actually ran at sunset (check traces)
3. Home Assistant wasn't restarted overnight (scenes don't persist)
4. Check sunrise automation conditions passed

### Wrong Holiday Activates (Priority Issue)

**Check**:
1. Verify date conditions in automation
2. Priority order should be: Halloween (1) > Diwali (2) > Christmas (3) > Thanksgiving (4)
3. Use separate automations instead of `choose` if conflicts occur
4. Check each automation's conditions in YAML

---

## Advanced Customization

### Adjust Trigger Times

**Start lights earlier**:
```yaml
triggers:
  - trigger: sun
    event: sunset
    offset: "-00:30:00"  # 30 minutes before sunset
```

**Keep lights on longer**:
```yaml
triggers:
  - trigger: sun
    event: sunrise
    offset: "01:00:00"  # 1 hour after sunrise
```

### Customize WLED Effect Settings

**Adjust intensity and speed**:
```yaml
- action: number.set_value
  target:
    entity_id: number.spaceship_earth_intensity
  data:
    value: 180  # Lower = more subtle (range: 0-255)

- action: number.set_value
  target:
    entity_id: number.spaceship_earth_speed
  data:
    value: 120  # Lower = slower twinkling (range: 0-255)
```

### Add More Holidays

1. Create new scene in Hue app
2. Copy existing automation YAML
3. Update date condition for new holiday
4. Assign priority level (higher numbers = lower priority)

### Disable Specific Holidays

Simply disable the automation:
1. Go to **Settings** → **Automations & Scenes**
2. Find automation to disable
3. Toggle **OFF**

---

## Reference Information

### Entity IDs Reference

**WLED**:
- `light.spaceship_earth`
- `number.spaceship_earth_intensity`
- `number.spaceship_earth_speed`

**Hue Scenes**:
- `scene.halloween_outdoor`
- `scene.christmas_outdoor`
- `scene.diwali_outdoor`
- `scene.thanksgiving_outdoor`

**Hue Lights** (12 total):
- `light.hue_calla_bollard_1` through `light.hue_calla_bollard_5`
- `light.hue_outdoor_spot_1` through `light.hue_outdoor_spot_6`
- `light.garage_light_1` and `light.garage_light_2`

**Input Helpers**:
- `input_datetime.diwali_start_date`
- `input_datetime.diwali_end_date`

**Sun**:
- `sun.sun` (state: `above_horizon` or `below_horizon`)

### Color Reference (RGB)

**Halloween**:
- Orange: `[255, 165, 0]`
- Purple: `[128, 0, 128]`

**Christmas**:
- Red: `[255, 0, 0]`
- Green: `[0, 255, 0]`
- White: `[255, 255, 255]`

**Diwali**:
- Gold: `[255, 215, 0]`
- Amber: `[255, 191, 0]`
- Orange: `[255, 165, 0]`

**Thanksgiving**:
- Dark Orange: `[255, 140, 0]`
- Amber: `[255, 191, 0]`
- Brown: `[139, 69, 19]`

### Useful Documentation Links

- **OpenHue API**: https://www.openhue.io/api
- **OpenHue GitHub**: https://github.com/openhue/openhue-api
- **WLED Documentation**: https://kno.wled.ge/
- **Home Assistant Automation**: https://www.home-assistant.io/docs/automation/
- **Hue Integration**: https://www.home-assistant.io/integrations/hue/
- **WLED Integration**: https://www.home-assistant.io/integrations/wled/

---

## Next Steps

✅ **You're all set!** Your holiday lights will now automatically activate at sunset on the appropriate dates and restore at sunrise.

**Consider adding**:
- Notifications when holiday scenes activate
- Dashboard cards to manually control scenes
- Additional holidays (Valentine's Day, Independence Day, etc.)
- Integration with weather (skip activation if raining)
- Voice control via Google Assistant/Alexa

**Get support**:
- Check Home Assistant logs for errors
- Review automation traces for debugging
- Consult OpenHue API documentation for advanced Hue control
- Visit Home Assistant community forums

---

**Document Version**: 1.0  
**Last Updated**: 2025-11-03  
**Estimated Setup Time**: 30-45 minutes  
**Difficulty**: Intermediate
