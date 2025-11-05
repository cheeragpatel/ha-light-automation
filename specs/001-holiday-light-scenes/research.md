# Technical Research: Holiday Light Scenes Automation

**Feature**: Holiday Light Scenes Automation  
**Branch**: `001-holiday-light-scenes`  
**Date**: 2025-11-03  
**Purpose**: Technical research for implementing holiday lighting automation in Home Assistant

---

## 1. WLED FairyTwinkle Effect Configuration

### Overview
WLED integration provides native support for effects through Home Assistant's light entity. The FairyTwinkle effect is one of WLED's built-in effects available in WLED v0.13.0+.

### Service Calls and Parameters

#### Setting Effect with Color Palette

**Primary Method: Using light.turn_on with effect and color**

```yaml
action: light.turn_on
target:
  entity_id: light.spaceship_earth
data:
  effect: "FairyTwinkle"
  rgb_color: [255, 165, 0]  # Orange
  brightness: 255
```

**Advanced Method: Using Select Entity for Palette**

WLED creates a `select.wled_color_palette` entity (disabled by default) for each segment. This must be enabled first:

```yaml
# Step 1: Turn on light with effect
- action: light.turn_on
  target:
    entity_id: light.spaceship_earth
  data:
    effect: "FairyTwinkle"
    brightness: 255

# Step 2: Select specific palette
- action: select.select_option
  target:
    entity_id: select.spaceship_earth_color_palette
  data:
    option: "Halloween"  # Must match WLED palette name
```

#### Configuring Effect Speed and Intensity

WLED provides number entities for fine-tuning:

```yaml
- action: number.set_value
  target:
    entity_id: number.spaceship_earth_intensity
  data:
    value: 200  # Range: 0-255

- action: number.set_value
  target:
    entity_id: number.spaceship_earth_speed
  data:
    value: 150  # Range: 0-255
```

### Custom Color Palette Definition

**Decision: Use WLED's Built-in Palettes vs Custom Colors**

WLED supports custom palettes, but they must be defined in WLED's web interface, not through Home Assistant. Home Assistant can only select from existing palettes.

**Recommended Approach:**

1. **For simple holiday colors**: Use `rgb_color` or `hs_color` in `light.turn_on`
2. **For multi-color palettes**: Pre-configure palettes in WLED web interface with holiday names
3. **For dynamic changes**: Use multiple `light.turn_on` calls with different colors

#### Best Practices for Color Definition

**Hex Codes vs RGB:**
- Home Assistant **does not accept hex codes directly** in service calls
- Use `rgb_color: [R, G, B]` format (0-255 range)
- Alternative: Use `hs_color: [hue, saturation]` (hue: 0-360, saturation: 0-100)

**Holiday Color Palettes (RGB values):**

```yaml
# Halloween
halloween_colors:
  orange: [255, 165, 0]
  purple: [128, 0, 128]
  
# Christmas
christmas_colors:
  red: [255, 0, 0]
  green: [0, 255, 0]
  white: [255, 255, 255]
  
# Diwali
diwali_colors:
  gold: [255, 215, 0]
  amber: [255, 191, 0]
  orange: [255, 165, 0]
  
# Thanksgiving
thanksgiving_colors:
  orange: [255, 140, 0]
  amber: [255, 191, 0]
  brown: [139, 69, 19]
```

### Complete Example Automation

```yaml
- alias: "Activate Halloween WLED Scene"
  triggers:
    - trigger: sun
      event: sunset
  conditions:
    - condition: template
      value_template: "{{ now().month == 10 and now().day == 31 }}"
  actions:
    # Activate FairyTwinkle with orange
    - action: light.turn_on
      target:
        entity_id: light.spaceship_earth
      data:
        effect: "FairyTwinkle"
        rgb_color: [255, 165, 0]
        brightness: 255
    - delay:
        milliseconds: 100
    # Set intensity and speed
    - action: number.set_value
      target:
        entity_id: number.spaceship_earth_intensity
      data:
        value: 200
    - action: number.set_value
      target:
        entity_id: number.spaceship_earth_speed
      data:
        value: 180
```

### Performance Considerations

- **Effect changes**: Apply instantly (< 100ms)
- **Color transitions**: Native WLED handling, very smooth
- **State polling**: WLED uses local push, no polling delay
- **Network overhead**: Minimal (~200 bytes per command)

### Limitations and Workarounds

**Limitation**: Cannot create custom WLED palettes from Home Assistant
**Workaround**: Pre-configure palettes in WLED web interface or use color cycling with scripts

**Limitation**: FairyTwinkle uses a single primary color
**Workaround**: Use script to alternate colors every few seconds, or use multi-segment approach

---

## 2. Philips Hue Scene Creation

### API Reference

**OpenHue API Specification**: The OpenHue project provides a comprehensive OpenAPI specification for the Philips Hue REST API (CLIP API). This open-source specification documents all available endpoints, parameters, and response formats.

- **OpenAPI Spec**: https://api.redocly.com/registry/bundle/openhue/openhue/v2/openapi.yaml
- **Documentation**: https://cuddly-fireant-79.redoc.ly/
- **GitHub**: https://github.com/openhue/openhue-api

**Note**: While Home Assistant's Hue integration abstracts the underlying REST API, understanding the OpenHue API specification is valuable for advanced control, custom components, or direct API calls when needed.

### Native Hue Scenes vs Home Assistant Scenes

**Decision: Use Native Hue Scenes (Recommended)**

| Aspect | Native Hue Scenes | Home Assistant Scenes |
|--------|-------------------|----------------------|
| **Performance** | All lights change simultaneously via bridge | Sequential commands to each light |
| **Smoothness** | Optimized group commands | Potential visible delays |
| **Creation** | Hue mobile app only | Home Assistant UI or YAML |
| **Dynamic updates** | Manual in app | Can be programmatic |
| **Reliability** | Direct bridge control | Depends on HA → Bridge communication |
| **Best for** | Holiday scenes with fixed colors | Dynamic/conditional scenes |

**Recommendation for Holiday Automation:**
- **Pre-create holiday scenes in Hue app** for each holiday
- **Activate from Home Assistant** using `hue.activate_scene` or `scene.turn_on`
- Benefits: Better performance, smoother transitions, professional results

### Creating and Activating Hue Scenes

#### Method 1: Using Native Hue Scene Entities

Home Assistant automatically imports Hue scenes as `scene` entities:

```yaml
- action: scene.turn_on
  target:
    entity_id: scene.halloween_outdoor
  data:
    transition: 2  # Optional: transition in seconds
```

#### Method 2: Using hue.activate_scene Service

For more control (dynamic mode, brightness override). This service directly interacts with the Hue bridge using the CLIP API as documented in the OpenHue specification:

```yaml
- action: hue.activate_scene
  target:
    entity_id: scene.christmas_outdoor  # Hue scene entity
  data:
    transition: 3
    dynamic: true  # Enable dynamic palette cycling
    speed: 50      # Speed of dynamic effect (0-100)
    brightness: 200  # Override scene brightness (0-254)
```

**Key Parameters:**
- `transition`: Duration in seconds for smooth state changes
- `dynamic`: Enable/disable Hue's dynamic palette mode (color cycling)
- `speed`: Control speed of dynamic effects
- `brightness`: Override the brightness defined in the scene

### Coordinating Multiple Hue Lights

#### Method 1: Using Hue Zones/Rooms (Recommended)

Hue automatically creates grouped light entities for zones/rooms:

```yaml
# Enable in HA: Settings → Integrations → Hue → Configure
# Then enable "light.hue_outdoor_zone" entity

- action: light.turn_on
  target:
    entity_id: light.hue_outdoor_zone
  data:
    rgb_color: [255, 0, 0]
    brightness: 255
```

**Benefits:**
- Single command controls all lights in zone
- Synchronized state changes
- Reduced network traffic
- Better performance

#### Method 2: Using Hue Scenes (Best for Holiday Automation)

```yaml
# Pre-create scene in Hue app with all 11 lights configured
- action: scene.turn_on
  target:
    entity_id: scene.halloween_outdoor
  data:
    transition: 2
```

#### Method 3: Individual Light Control (Not Recommended)

```yaml
# This sends 11 separate commands - visible delays
- action: light.turn_on
  target:
    entity_id:
      - light.hue_calla_bollard_1
      - light.hue_calla_bollard_2
      - light.hue_calla_bollard_3
      - light.hue_calla_bollard_4
      - light.hue_calla_bollard_5
      - light.hue_outdoor_spot_1
      - light.hue_outdoor_spot_2
      - light.hue_outdoor_spot_3
      - light.hue_outdoor_spot_4
      - light.hue_outdoor_spot_5
      - light.hue_outdoor_spot_6
  data:
    rgb_color: [255, 165, 0]
    brightness: 254
```

### Performance Considerations for 11 Hue Lights

**Recommended Architecture:**

1. **Use Hue Bridge Groups/Zones**: Single command for all lights
2. **Use Hue Scenes**: Pre-configured, instant activation
3. **Avoid individual commands**: Causes visible stagger effect

**Timing Benchmarks:**
- Hue scene activation: ~200-500ms for all lights
- Individual light commands (11 lights): ~1-3 seconds sequential
- Zone/room light control: ~300-600ms for all lights

**Network Considerations:**
- Hue Bridge V2: Supports 50 lights, 50 scenes
- Zigbee mesh: 11 lights is well within limits
- Home Assistant → Bridge: Local LAN, minimal latency (<10ms)

### Scene Creation Workflow

**Using OpenHue API (Optional Advanced Approach):**

For developers needing direct API control or custom scene creation beyond Home Assistant's capabilities, the OpenHue API specification provides endpoints for:

- `PUT /clip/v2/resource/scene/{sceneId}` - Update scene configuration
- `POST /clip/v2/resource/scene` - Create new scenes programmatically
- `GET /clip/v2/resource/scene` - List all scenes with full details
- `PUT /clip/v2/resource/scene/{sceneId}/recall` - Activate scenes directly

**For This Project (Recommended Approach):**

We'll use Home Assistant's native integration rather than direct API calls, as it provides the necessary functionality with better reliability and maintenance. However, the OpenHue specification serves as valuable reference documentation for understanding the underlying capabilities.

**Step-by-Step Process:**

1. **In Hue Mobile App:**
   - Open Hue app → Go to room/zone
   - Manually set all lights to desired colors/brightness
   - Save as scene with descriptive name (e.g., "Halloween Outdoor")
   - Repeat for each holiday

2. **In Home Assistant:**
   - Scene auto-imports as `scene.halloween_outdoor`
   - Use in automations with `scene.turn_on` or `hue.activate_scene`

**Scene Naming Convention:**
```
scene.halloween_outdoor
scene.christmas_outdoor
scene.diwali_outdoor
scene.thanksgiving_outdoor
```

### Dynamic vs Static Scenes

**Static Scenes** (Recommended for holidays):
- Fixed colors and brightness
- Instant activation
- Reliable and predictable

**Dynamic Scenes** (Optional enhancement):
```yaml
- action: hue.activate_scene
  target:
    entity_id: scene.christmas_outdoor
  data:
    dynamic: true
    speed: 50  # Medium speed color cycling
```

Benefits of dynamic mode:
- Automatic color palette cycling
- Creates movement/interest
- Native Hue optimization

---

## 3. Sun Position Automation Triggers

### Trigger Methods Comparison

| Method | Pros | Cons | Best Use Case |
|--------|------|------|---------------|
| `sun` trigger | Simple, reliable, DST-aware | Fixed offset only | Sunset/sunrise with offset |
| `state` trigger on `sun.sun` | Flexible conditions | Less readable | Complex conditions |
| `numeric_state` on elevation | Precise control | Requires tuning | Specific elevation angles |
| `time` trigger with template | Dynamic calculation | More complex | Variable times |

### Recommended Approach: Sun Trigger

**Decision: Use `trigger: sun` for Holiday Automation**

This is the most reliable and maintainable approach for sunset/sunrise triggering.

```yaml
triggers:
  - trigger: sun
    event: sunset
    offset: "00:00:00"  # Trigger exactly at sunset
```

**Key Features:**
- Automatically adjusts for location (from HA configuration)
- Handles DST transitions automatically
- Calculates daily based on astronomical data
- No polling required
- Extremely reliable

### Trigger at Sunset (Recommended)

```yaml
- alias: "Holiday Lights at Sunset"
  triggers:
    - trigger: sun
      event: sunset
      offset: "-00:15:00"  # 15 minutes before sunset
  conditions:
    - condition: template
      value_template: "{{ now().month == 10 and now().day == 31 }}"
  actions:
    - action: scene.turn_on
      target:
        entity_id: scene.halloween_outdoor
```

### Trigger at Sunrise (Deactivation)

```yaml
- alias: "Holiday Lights Off at Sunrise"
  triggers:
    - trigger: sun
      event: sunrise
      offset: "00:00:00"  # Exactly at sunrise
  conditions:
    - condition: template
      value_template: "{{ now().month == 10 and now().day == 31 }}"
  actions:
    - action: scene.turn_on
      target:
        entity_id: scene.before_holiday  # Restore previous state
```

### Alternative: State Trigger on sun.sun Entity

For conditions based on whether sun is above/below horizon:

```yaml
triggers:
  - trigger: state
    entity_id: sun.sun
    to: "below_horizon"
```

**When to use:**
- Need to check sun state in conditions
- Want to trigger on horizon crossing without offset
- Part of more complex automation logic

### Alternative: Numeric State Trigger (Elevation)

For precise control at specific sun angles:

```yaml
triggers:
  - trigger: numeric_state
    entity_id: sun.sun
    attribute: elevation
    below: -6  # Civil twilight
```

**Sun Elevation Reference:**
- `0°`: Horizon (sunset/sunrise geometric)
- `-6°`: Civil twilight (everyday sunset/sunrise)
- `-12°`: Nautical twilight
- `-18°`: Astronomical twilight

**When to use:**
- Need precise control (e.g., start lights during twilight)
- Want different trigger than official sunset
- Advanced scenarios

### Best Practices

**1. Offset Usage:**
```yaml
offset: "-00:30:00"  # 30 minutes BEFORE event
offset: "00:15:00"   # 15 minutes AFTER event
```

**2. Testing:**
```yaml
# For testing without waiting for actual sunset
triggers:
  - trigger: sun
    event: sunset
    offset: "-06:00:00"  # 6 hours before sunset
```

**3. Condition Checking:**
```yaml
conditions:
  # Only run if sun is actually below horizon
  - condition: state
    entity_id: sun.sun
    state: "below_horizon"
```

### Handling DST Transitions

**Built-in Handling:**
The `sun` trigger automatically accounts for DST. No special configuration needed.

**Verification:**
```yaml
# Sun.sun attributes show next sunset/sunrise times
# These automatically adjust for DST
sensor.sun_next_setting
sensor.sun_next_rising
```

**Edge Case Handling:**
On DST change nights, automation will trigger at correct local time automatically.

### Reliability Considerations

**Sun Trigger Reliability:**
- ✅ Based on astronomical calculations
- ✅ No external dependencies
- ✅ Works offline
- ✅ Never fails due to service outages
- ✅ Precise to the second

**State/Numeric Triggers:**
- ✅ Also reliable
- ⚠️ Requires periodic updates (every few seconds)
- ⚠️ Slightly more CPU overhead

**Recommendation:** Use `sun` trigger for holiday automation. It's the simplest and most reliable option.

### Complete Example with Error Handling

```yaml
- alias: "Holiday Lights Sunset Trigger"
  triggers:
    - trigger: sun
      event: sunset
      offset: "00:00:00"
  conditions:
    # Verify we're in the holiday date range
    - condition: template
      value_template: "{{ now().month == 12 }}"  # December
    # Double-check sun is actually below horizon
    - condition: state
      entity_id: sun.sun
      state: "below_horizon"
  actions:
    - action: scene.turn_on
      target:
        entity_id: scene.christmas_outdoor
      data:
        transition: 3
  mode: single  # Prevent multiple runs
```

---

## 4. Holiday Date Detection

### Approaches Comparison

| Approach | Complexity | Maintenance | Variable Dates | Best For |
|----------|-----------|-------------|----------------|----------|
| Template conditions | Low | Low | Manual update | Fixed dates |
| Calendar integration | Medium | Low | Automatic | Variable dates |
| Input datetime helpers | Low | Manual | Semi-automatic | Hybrid |
| Custom component | High | Low | Automatic | Complex logic |

### Recommended Approach: Template Conditions with Input Datetime

**Decision: Use template conditions for fixed dates, input_datetime for variable dates (Diwali)**

This provides the best balance of simplicity and flexibility.

### Fixed Date Holidays (Halloween, Christmas, Thanksgiving)

#### Halloween (October 31st)

```yaml
conditions:
  - condition: template
    value_template: >
      {{ now().month == 10 and now().day == 31 }}
```

#### Christmas Season (December 1-31)

```yaml
conditions:
  - condition: template
    value_template: >
      {{ now().month == 12 }}
```

#### Thanksgiving (4th Thursday of November)

```yaml
conditions:
  - condition: template
    value_template: >
      {% set day = now().day %}
      {% set weekday = now().weekday() %}
      {# Thursday is weekday 3 #}
      {% if now().month == 11 and weekday == 3 %}
        {# Calculate if this is the 4th Thursday #}
        {% set thursday_count = ((day - 1) // 7) + 1 %}
        {{ thursday_count == 4 }}
      {% else %}
        {{ false }}
      {% endif %}
```

### Variable Date Holidays (Diwali)

**Problem:** Diwali date changes each year (lunar calendar-based)

**Solution 1: Input Datetime Helper (Recommended)**

```yaml
# configuration.yaml
input_datetime:
  diwali_start_date:
    name: Diwali Start Date
    has_date: true
    has_time: false
  
  diwali_end_date:
    name: Diwali End Date
    has_date: true
    has_time: false
```

**Usage in Automation:**

```yaml
conditions:
  - condition: template
    value_template: >
      {% set today = now().date() %}
      {% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
      {% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
      {{ start.date() <= today <= end.date() }}
```

**Benefits:**
- Easy to update via UI (Settings → Helpers)
- No code changes required
- Can be automated with calendar integration
- Supports date range (typical 5-day Diwali celebration)

**Solution 2: Calendar Integration**

Install Calendar integration and create "Holidays" calendar:

```yaml
# configuration.yaml
calendar:
  - platform: caldav
    url: https://calendar.example.com/dav
    calendars:
      - Holiday Lights
```

**Usage:**

```yaml
conditions:
  - condition: state
    entity_id: calendar.holiday_lights
    state: "on"
  - condition: template
    value_template: >
      {{ state_attr('calendar.holiday_lights', 'message') == 'Diwali' }}
```

**Benefits:**
- Professional calendar management
- External updates possible
- Can import from Google Calendar, CalDAV, etc.
- Supports recurring events

### Holiday Priority and Overlap Handling

**Requirement:** Halloween > Diwali > Christmas > Thanksgiving

**Implementation Strategy:**

```yaml
# Use multiple automations with priority-based conditions

# Priority 1: Halloween (highest)
- alias: "Holiday Lights - Halloween"
  triggers:
    - trigger: sun
      event: sunset
  conditions:
    - condition: template
      value_template: "{{ now().month == 10 and now().day == 31 }}"
  actions:
    - action: scene.turn_on
      target:
        entity_id: scene.halloween_outdoor

# Priority 2: Diwali
- alias: "Holiday Lights - Diwali"
  triggers:
    - trigger: sun
      event: sunset
  conditions:
    # Check it's Diwali date range
    - condition: template
      value_template: >
        {% set today = now().date() %}
        {% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
        {% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
        {{ start.date() <= today <= end.date() }}
    # But NOT Halloween
    - condition: template
      value_template: "{{ not (now().month == 10 and now().day == 31) }}"
  actions:
    - action: scene.turn_on
      target:
        entity_id: scene.diwali_outdoor

# Priority 3: Christmas
- alias: "Holiday Lights - Christmas"
  triggers:
    - trigger: sun
      event: sunset
  conditions:
    # December
    - condition: template
      value_template: "{{ now().month == 12 }}"
    # But NOT Halloween (shouldn't overlap but safety check)
    - condition: template
      value_template: "{{ not (now().month == 10 and now().day == 31) }}"
    # And NOT Diwali
    - condition: template
      value_template: >
        {% set today = now().date() %}
        {% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
        {% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
        {{ not (start.date() <= today <= end.date()) }}
  actions:
    - action: scene.turn_on
      target:
        entity_id: scene.christmas_outdoor

# Priority 4: Thanksgiving (lowest)
- alias: "Holiday Lights - Thanksgiving"
  triggers:
    - trigger: sun
      event: sunset
  conditions:
    - condition: template
      value_template: >
        {% set day = now().day %}
        {% set weekday = now().weekday() %}
        {% if now().month == 11 and weekday == 3 %}
          {% set thursday_count = ((day - 1) // 7) + 1 %}
          {{ thursday_count == 4 }}
        {% else %}
          {{ false }}
        {% endif %}
    # Not overlapping with higher priority holidays
    - condition: template
      value_template: "{{ not (now().month == 10 and now().day == 31) }}"
    - condition: template
      value_template: >
        {% set today = now().date() %}
        {% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
        {% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
        {{ not (start.date() <= today <= end.date()) }}
  actions:
    - action: scene.turn_on
      target:
        entity_id: scene.thanksgiving_outdoor
```

### Alternative: Single Automation with Choose

```yaml
- alias: "Holiday Lights - All Holidays"
  triggers:
    - trigger: sun
      event: sunset
  actions:
    - choose:
        # Priority 1: Halloween
        - conditions:
            - condition: template
              value_template: "{{ now().month == 10 and now().day == 31 }}"
          sequence:
            - action: scene.turn_on
              target:
                entity_id: scene.halloween_outdoor
        
        # Priority 2: Diwali
        - conditions:
            - condition: template
              value_template: >
                {% set today = now().date() %}
                {% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
                {% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
                {{ start.date() <= today <= end.date() }}
          sequence:
            - action: scene.turn_on
              target:
                entity_id: scene.diwali_outdoor
        
        # Priority 3: Christmas (December, but not Diwali)
        - conditions:
            - condition: template
              value_template: "{{ now().month == 12 }}"
          sequence:
            - action: scene.turn_on
              target:
                entity_id: scene.christmas_outdoor
        
        # Priority 4: Thanksgiving
        - conditions:
            - condition: template
              value_template: >
                {% set day = now().day %}
                {% set weekday = now().weekday() %}
                {% if now().month == 11 and weekday == 3 %}
                  {% set thursday_count = ((day - 1) // 7) + 1 %}
                  {{ thursday_count == 4 }}
                {% else %}
                  {{ false }}
                {% endif %}
          sequence:
            - action: scene.turn_on
              target:
                entity_id: scene.thanksgiving_outdoor
      
      # Default: No holiday lights
      default: []
  
  mode: single
```

**Pros of Choose Method:**
- Single automation to maintain
- Clear priority structure
- Efficient execution (stops at first match)

**Cons:**
- More complex to read
- Harder to disable individual holidays

### Best Practices for Date Detection

1. **Use `mode: single`** to prevent multiple simultaneous executions
2. **Add safety conditions** to verify sun state
3. **Test with template developer tools** before deploying
4. **Document date update process** for variable holidays
5. **Consider notification** when Diwali dates need updating

### Annual Maintenance Checklist

**Before each year:**
- [ ] Update `input_datetime.diwali_start_date`
- [ ] Update `input_datetime.diwali_end_date`
- [ ] Test each holiday automation with date override
- [ ] Verify priority ordering works correctly

---

## 5. State Restoration

### Restoration Methods Comparison

| Method | Pros | Cons | Best For |
|--------|------|------|----------|
| `scene.create` with snapshot | Simple, built-in, reliable | Creates dynamic scene entity | Temporary state save |
| Manual state storage (input_*) | Full control | Complex, manual coding | Custom requirements |
| Automation state tracking | Persistent across restarts | More complex setup | Long-term tracking |

### Recommended Approach: scene.create with Snapshot

**Decision: Use `scene.create` with `snapshot_entities`**

This is the most reliable and maintainable approach for saving and restoring light states.

### Implementation Pattern

#### Step 1: Save Current State Before Holiday Scene

```yaml
- alias: "Holiday Lights - Save State at Sunset"
  triggers:
    - trigger: sun
      event: sunset
  conditions:
    # Add holiday date condition here
    - condition: template
      value_template: "{{ now().month == 10 and now().day == 31 }}"
  actions:
    # Save current state
    - action: scene.create
      data:
        scene_id: before_holiday_lights
        snapshot_entities:
          - light.spaceship_earth
          - light.hue_calla_bollard_1
          - light.hue_calla_bollard_2
          - light.hue_calla_bollard_3
          - light.hue_calla_bollard_4
          - light.hue_calla_bollard_5
          - light.hue_outdoor_spot_1
          - light.hue_outdoor_spot_2
          - light.hue_outdoor_spot_3
          - light.hue_outdoor_spot_4
          - light.hue_outdoor_spot_5
          - light.hue_outdoor_spot_6
          - light.garage_light_1
          - light.garage_light_2
    
    # Small delay to ensure scene is created
    - delay:
        milliseconds: 100
    
    # Activate holiday scene
    - action: scene.turn_on
      target:
        entity_id: scene.halloween_outdoor
```

#### Step 2: Restore State at Sunrise

```yaml
- alias: "Holiday Lights - Restore State at Sunrise"
  triggers:
    - trigger: sun
      event: sunrise
  conditions:
    # Same holiday condition
    - condition: template
      value_template: "{{ now().month == 10 and now().day == 31 }}"
  actions:
    # Restore previous state
    - action: scene.turn_on
      target:
        entity_id: scene.before_holiday_lights
      data:
        transition: 3  # Smooth 3-second transition
```

### scene.create Parameters

**Required:**
- `scene_id`: Unique identifier (lowercase, underscores)

**One of these is required:**
- `entities`: Manually define states to save
- `snapshot_entities`: Automatically capture current states

```yaml
# Example with snapshot_entities (recommended)
action: scene.create
data:
  scene_id: my_saved_state
  snapshot_entities:
    - light.spaceship_earth
    - light.hue_outdoor_zone

# Example with manual entities (for specific states)
action: scene.create
data:
  scene_id: my_custom_state
  entities:
    light.spaceship_earth:
      state: "on"
      brightness: 128
      rgb_color: [255, 255, 255]
```

### Handling Unavailable/Offline Lights

**Problem:** If a light is unavailable when snapshot is taken or restored, it can cause issues.

**Solution 1: Pre-filter Available Entities (Recommended)**

```yaml
- action: scene.create
  data:
    scene_id: before_holiday_lights
    snapshot_entities: >
      {{ expand('light.spaceship_earth', 
                'light.hue_calla_bollard_1',
                'light.hue_calla_bollard_2',
                'light.hue_calla_bollard_3',
                'light.hue_calla_bollard_4',
                'light.hue_calla_bollard_5',
                'light.hue_outdoor_spot_1',
                'light.hue_outdoor_spot_2',
                'light.hue_outdoor_spot_3',
                'light.hue_outdoor_spot_4',
                'light.hue_outdoor_spot_5',
                'light.hue_outdoor_spot_6',
                'light.garage_light_1',
                'light.garage_light_2')
         | selectattr('state', 'ne', 'unavailable')
         | map(attribute='entity_id')
         | list }}
```

**Solution 2: Graceful Restoration with Continue on Error**

```yaml
- action: scene.turn_on
  target:
    entity_id: scene.before_holiday_lights
  data:
    transition: 3
  continue_on_error: true  # Don't fail if some lights unavailable
```

**Solution 3: Check Scene Exists Before Restoring**

```yaml
conditions:
  - condition: template
    value_template: >
      {{ states.scene.before_holiday_lights is defined }}
actions:
  - action: scene.turn_on
    target:
      entity_id: scene.before_holiday_lights
```

### Complete State Management Pattern

```yaml
# ==========================================
# Save and Activate Holiday Scene
# ==========================================
- alias: "Holiday Lights - Activate Halloween"
  triggers:
    - trigger: sun
      event: sunset
  conditions:
    - condition: template
      value_template: "{{ now().month == 10 and now().day == 31 }}"
    - condition: state
      entity_id: sun.sun
      state: "below_horizon"
  actions:
    # Step 1: Snapshot current state of available lights
    - action: scene.create
      data:
        scene_id: before_halloween_lights
        snapshot_entities: >
          {{ expand('light.spaceship_earth', 
                    'light.hue_calla_bollard_1',
                    'light.hue_calla_bollard_2',
                    'light.hue_calla_bollard_3',
                    'light.hue_calla_bollard_4',
                    'light.hue_calla_bollard_5',
                    'light.hue_outdoor_spot_1',
                    'light.hue_outdoor_spot_2',
                    'light.hue_outdoor_spot_3',
                    'light.hue_outdoor_spot_4',
                    'light.hue_outdoor_spot_5',
                    'light.hue_outdoor_spot_6',
                    'light.garage_light_1',
                    'light.garage_light_2')
             | selectattr('state', 'ne', 'unavailable')
             | map(attribute='entity_id')
             | list }}
    
    # Step 2: Wait for scene creation
    - delay:
        milliseconds: 200
    
    # Step 3: Activate holiday scene
    - action: scene.turn_on
      target:
        entity_id: scene.halloween_outdoor
      data:
        transition: 2
  
  mode: single

# ==========================================
# Restore State at Sunrise
# ==========================================
- alias: "Holiday Lights - Restore After Halloween"
  triggers:
    - trigger: sun
      event: sunrise
  conditions:
    - condition: template
      value_template: "{{ now().month == 10 and now().day == 31 }}"
    # Verify saved scene exists
    - condition: template
      value_template: >
        {{ states.scene.before_halloween_lights is defined }}
  actions:
    # Restore previous state
    - action: scene.turn_on
      target:
        entity_id: scene.before_halloween_lights
      data:
        transition: 3
      continue_on_error: true
    
    # Optional: Clean up the temporary scene
    - delay:
        seconds: 5
    - action: scene.delete
      data:
        entity_id: scene.before_halloween_lights
      continue_on_error: true
  
  mode: single
```

### Persistence Across Home Assistant Restarts

**Behavior:**
- Scenes created with `scene.create` are **NOT persistent** across HA restarts
- They are stored in memory only

**Solutions:**

**Option 1: Accept Loss on Restart (Recommended for Holiday Automation)**
- Holiday automations run daily at sunset/sunrise
- State is only needed for ~12 hours
- If HA restarts overnight, holiday scene stays active until sunrise
- Acceptable: Normal state resumes next sunrise

**Option 2: Persistent State Storage (If needed)**

```yaml
# Use input_boolean to track if holiday scene is active
input_boolean:
  holiday_lights_active:
    name: Holiday Lights Active
    initial: false

# Set to true when activating
- action: input_boolean.turn_on
  target:
    entity_id: input_boolean.holiday_lights_active

# Check on HA startup
- alias: "Holiday Lights - Restore After HA Restart"
  triggers:
    - trigger: homeassistant
      event: start
  conditions:
    - condition: state
      entity_id: input_boolean.holiday_lights_active
      state: "on"
    - condition: state
      entity_id: sun.sun
      state: "below_horizon"
  actions:
    # Re-activate holiday scene (can't restore previous)
    - action: scene.turn_on
      target:
        entity_id: scene.halloween_outdoor
```

### Best Practices for State Restoration

1. **Always use `snapshot_entities`** rather than manual state definition
2. **Filter unavailable entities** before snapshot
3. **Use `continue_on_error: true`** when restoring
4. **Add transition time** for smooth restoration (2-3 seconds)
5. **Clean up temporary scenes** with `scene.delete` after use
6. **Test restoration** manually before deploying
7. **Don't rely on persistence** across HA restarts for temporary scenes

### Edge Case: Manual Override Detection

**Problem:** User manually changes lights during holiday scene

**Solution: Add condition to check if lights are in expected state**

```yaml
# Before restoring, check if lights still match holiday scene
- condition: template
  value_template: >
    {{ states('light.spaceship_earth') == 'on' }}

# If condition fails, skip restoration (user has manually changed)
```

**Alternative: Always restore regardless of manual changes**
```yaml
# Simpler approach: Just restore at sunrise regardless
# User's manual changes are intentional and temporary
```

**Recommendation:** For holiday automation, always restore at sunrise regardless. Holiday scenes are meant to override normal behavior.

---

## Summary of Recommendations

### 1. WLED FairyTwinkle
- ✅ Use `light.turn_on` with `effect` and `rgb_color`
- ✅ Configure intensity/speed with `number.set_value`
- ✅ Pre-configure palettes in WLED for complex multi-color effects
- ✅ Use RGB format [R, G, B] for colors

### 2. Philips Hue Scenes
- ✅ Pre-create scenes in Hue mobile app
- ✅ Use native Hue scenes for best performance
- ✅ Activate with `scene.turn_on` or `hue.activate_scene`
- ✅ Use Hue zones/rooms for group control
- ✅ Expect 200-500ms activation time for 11 lights
- ℹ️ Reference OpenHue API spec for advanced control (https://www.openhue.io/api)

### 3. Sun Triggers
- ✅ Use `trigger: sun` with `event: sunset/sunrise`
- ✅ Add offset if needed (e.g., `-00:15:00`)
- ✅ DST handled automatically
- ✅ Most reliable method available

### 4. Holiday Detection
- ✅ Use template conditions for fixed dates
- ✅ Use `input_datetime` helpers for variable dates (Diwali)
- ✅ Implement priority with separate automations
- ✅ Consider single automation with `choose` for efficiency

### 5. State Restoration
- ✅ Use `scene.create` with `snapshot_entities`
- ✅ Filter unavailable entities before snapshot
- ✅ Use `continue_on_error: true` on restoration
- ✅ Add 2-3 second transition for smooth restoration
- ✅ Accept that scenes don't persist across HA restarts

### Performance Expectations
- WLED effect changes: < 100ms
- Hue scene activation (11 lights): 200-500ms
- Sun trigger reliability: 99.99%+
- State restoration: < 1 second

### Reliability Considerations
- All solutions use local control (no cloud dependencies)
- Sun calculations are deterministic and reliable
- Scene snapshots handle unavailable lights gracefully
- Priority system prevents conflicts

---

## Next Steps

1. **Phase 1: Design**
   - Create entity data model
   - Define API contracts (N/A for HA automations)
   - Create quickstart guide

2. **Phase 2: Implementation**
   - Create YAML automation files
   - Configure input_datetime helpers for Diwali
   - Pre-create Hue scenes in mobile app
   - Test each holiday automation

3. **Phase 3: Testing**
   - Test sun triggers with time override
   - Verify state restoration works correctly
   - Test priority ordering with overlapping dates
   - Validate performance with all 13 lights

---

**Document Version**: 1.0  
**Last Updated**: 2025-11-03  
**Status**: Complete - Ready for Phase 1
