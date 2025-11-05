# Quick Deployment Guide

**Time Required**: 30-45 minutes  
**Difficulty**: Intermediate

---

## Prerequisites Checklist

Before deploying, ensure you have:

- [ ] Home Assistant Core 2024.1+ installed and running
- [ ] WLED firmware 0.13.0+ on your Spaceship Earth light
- [ ] Philips Hue Bridge V2 connected
- [ ] 12 Hue outdoor lights configured in Hue app
- [ ] WLED integration added to Home Assistant
- [ ] Philips Hue integration added to Home Assistant
- [ ] Sun integration configured (automatic in HA)

---

## Step 1: Install Package Files (5 minutes)

### Option A: Copy to Existing HA Installation

```bash
# Copy package directory to your Home Assistant config
cp -r config/packages/holiday_lights /path/to/homeassistant/config/packages/

# If packages directory doesn't exist, create it:
mkdir -p /path/to/homeassistant/config/packages
cp -r config/packages/holiday_lights /path/to/homeassistant/config/packages/
```

### Option B: Manual File Creation

If you prefer to create files manually:

1. Create directory: `config/packages/holiday_lights/`
2. Copy contents from:
   - `automations.yaml`
   - `input_datetime.yaml`
3. Optionally copy: `README.md`, `example_config.yaml`

---

## Step 2: Enable Packages in Configuration (2 minutes)

Edit your `configuration.yaml`:

```yaml
homeassistant:
  packages: !include_dir_named packages
```

If you already have a `homeassistant:` section, just add the `packages` line to it.

---

## Step 4: Verify Entity IDs (5 minutes)

Check that your entity IDs match what's in the automations and scripts. If different, update the files.

### WLED Entities
- `light.spaceship_earth`
- `number.spaceship_earth_intensity`
- `number.spaceship_earth_speed`

### Philips Hue Lights (12 total)
```
light.hue_calla_bollard_1
light.hue_calla_bollard_2
light.hue_calla_bollard_3
light.hue_calla_bollard_4
light.hue_calla_bollard_5
light.hue_outdoor_spot_1
light.hue_outdoor_spot_2
light.hue_outdoor_spot_3
light.hue_outdoor_spot_4
light.hue_outdoor_spot_5
light.hue_outdoor_spot_6
light.garage_light_1
light.garage_light_2
```

**To find your entities:**
1. Go to Developer Tools → States
2. Filter by `light.`
3. Note down your actual entity IDs
4. Update `scripts.yaml` if needed (search and replace)

---

## Step 5: Restart Home Assistant (2 minutes)

Restart to load new configuration:

1. Go to Settings → System → Restart
2. Click "Restart Home Assistant"
3. Wait for restart to complete (~30-60 seconds)

**After restart, verify:**
1. Go to Settings → Automations & Scenes
2. You should see 8 new automations (4 activate, 4 deactivate)
3. Go to Settings → Automations & Scenes → Scripts tab
4. You should see 4 new scripts (holiday color scripts)
5. Go to Developer Tools → States
6. Verify all light entities are available

---

## Step 6: Set Diwali Dates (2 minutes)

1. Go to Settings → Devices & Services → Helpers
2. Find "Diwali Start Date" and "Diwali End Date"
3. Set dates for 2025: **November 1 to November 5**
4. Update annually before Diwali

---

## Step 7: Test Automations (15 minutes)

### Test Halloween

1. Go to Developer Tools → Services
2. **Option A - Test Full Automation:**
   - Call service: `automation.trigger`
   - Target: `automation.holiday_lights_halloween_activate`
   - Data: `skip_condition: true`
3. **Option B - Test Just Colors:**
   - Call service: `script.create_halloween_hue_scene`

**Expected Result:**
- Spaceship Earth turns orange with FairyTwinkle
- All 12 Hue lights display Halloween colors (orange/purple pattern)
- Scene snapshot created

**Test Deactivation:**
1. Call service: `automation.trigger`
2. Target: `automation.holiday_lights_halloween_deactivate`
3. Data: `skip_condition: true`
4. Lights should return to previous state

### Test Individual Color Scripts

Test each script directly to verify Hue colors work:

```yaml
# Halloween colors
service: script.create_halloween_hue_scene

# Christmas colors  
service: script.create_christmas_hue_scene

# Diwali colors
service: script.create_diwali_hue_scene

# Thanksgiving colors
service: script.create_thanksgiving_hue_scene
```

### Repeat for Other Holidays

Test complete automations:
- Christmas: `automation.holiday_lights_christmas_activate`
- Diwali: `automation.holiday_lights_diwali_activate`
- Thanksgiving: `automation.holiday_lights_thanksgiving_activate`

---

## Step 8: Verify Configuration (5 minutes)

Check Home Assistant configuration for errors:

1. Go to Developer Tools → YAML
2. Click "Check Configuration"
3. Fix any errors reported
4. If errors exist, review automation YAML syntax

**Common Issues:**
- Indentation errors (use 2 spaces, not tabs)
- Missing entity IDs
- Typos in scene names

---

## Step 9: Check Automation Traces (Optional)

View what happened during tests:

1. Go to Settings → Automations & Scenes
2. Click on "Holiday Lights - Halloween Activate"
3. Click "Traces" tab
4. View the most recent execution
5. Check for any errors or warnings

---

## Troubleshooting

### Automations Don't Appear After Restart

**Cause**: Package not loaded or YAML error

**Fix:**
1. Check Developer Tools → YAML → Check Configuration
2. Verify `packages: !include_dir_named packages` in configuration.yaml
3. Check file location: `config/packages/holiday_lights/automations.yaml`

### Hue Scenes Not Found

**Cause**: Scenes not created or names don't match

**Fix:**
1. Verify scenes exist in Hue app
2. Check exact spelling: "Halloween Outdoor" not "halloween outdoor"
3. Restart Home Assistant to reimport scenes

### WLED Effect Doesn't Work

**Cause**: Firmware too old or wrong effect name

**Fix:**
1. Check WLED firmware version (needs 0.13.0+)
2. Verify effect name: "FairyTwinkle" (exact case)
3. Test effect manually in WLED web interface first

### Some Lights Not Responding

**Cause**: Lights unavailable or wrong entity IDs

**Fix:**
1. Check Developer Tools → States for entity availability
2. Verify entity IDs match your setup
3. Update `automations.yaml` with correct entity IDs

### Priority Not Working

**Cause**: Multiple automations triggering

**Fix:**
1. Check automation conditions in traces
2. Verify priority conditions are present
3. Use `mode: single` to prevent concurrent runs (already set)

---

## Configuration Check Commands

```bash
# Check Home Assistant configuration
ha core check

# Restart Home Assistant
ha core restart

# View logs
ha core logs

# Check automation specific
ha automation list
ha automation info automation.holiday_lights_halloween_activate
```

---

## Next Steps After Deployment

### Monitor First Sunset

Wait for actual sunset on a holiday date and verify:
1. Automation triggers automatically
2. All lights coordinate correctly
3. No errors in logs

### Set Calendar Reminders

- **Before each year**: Update Diwali dates
- **Before October**: Test Halloween automation
- **Before December**: Test Christmas automation
- **Before November**: Test Thanksgiving automation

### Optional Enhancements

1. Add notification when lights activate
2. Create dashboard card for manual control
3. Add weather conditions (skip if raining)
4. Add more holidays
5. Create automation to remind you to update Diwali dates

---

## Validation Checklist

Before considering deployment complete:

- [ ] All 8 automations visible in Automations page
- [ ] All 4 scripts visible in Scripts page
- [ ] WLED entity exists and responds
- [ ] All 12 Hue light entities available
- [ ] Input datetime helpers created for Diwali
- [ ] Manual trigger test passes for each holiday
- [ ] Individual script tests pass for each holiday
- [ ] State restoration works (lights return to previous state)
- [ ] No errors in Home Assistant logs
- [ ] Configuration check passes
- [ ] Diwali dates set for current year

---

## Support Resources

- **Quickstart Guide**: `specs/001-holiday-light-scenes/quickstart.md`
- **Package README**: `config/packages/holiday_lights/README.md`
- **Example Config**: `config/packages/holiday_lights/example_config.yaml`
- **Implementation Status**: `IMPLEMENTATION_STATUS.md`
- **Feature Spec**: `specs/001-holiday-light-scenes/spec.md`

---

## Success!

If all checks pass, your holiday lighting automation is ready to go! 🎉

The automations will now:
- Activate automatically at sunset on holiday dates
- Display beautiful coordinated scenes
- Restore previous states at sunrise
- Handle errors gracefully

Enjoy your automated holiday lighting! 🎃🎄🪔🦃

---

**Deployment Date**: 2025-11-03  
**Estimated Time**: 30-45 minutes  
**Status**: Ready for production use
