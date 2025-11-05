# Data Model: Holiday Light Scenes Automation

**Feature**: Holiday Light Scenes Automation  
**Branch**: `001-holiday-light-scenes`  
**Date**: 2025-11-03

---

## Overview

This document defines the data entities and their relationships for the holiday lighting automation system. Since this is a Home Assistant automation feature (not a traditional application), the "entities" represent Home Assistant entities, configuration structures, and their relationships.

---

## Entity Definitions

### 1. Holiday Configuration

Represents the configuration for a specific holiday's lighting scene.

**Attributes:**
- `holiday_id` (string): Unique identifier (e.g., "halloween", "christmas", "diwali", "thanksgiving")
- `display_name` (string): Human-readable name (e.g., "Halloween", "Christmas")
- `priority` (integer): Priority level for overlap resolution (1=highest, 4=lowest)
- `date_type` (enum): "fixed" or "variable"
- `activation_dates` (DateRange): When the holiday lighting should be active
- `wled_config` (WLEDSceneConfig): Configuration for WLED lights
- `hue_config` (HueSceneConfig): Configuration for Hue lights

**Validation Rules:**
- `holiday_id` must be unique across all holidays
- `priority` must be 1-4, unique per holiday
- `activation_dates` must not be empty
- At least one of `wled_config` or `hue_config` must be present

**State Transitions:**
- Inactive → Active (when current date/time matches activation criteria)
- Active → Inactive (at sunrise or when date range ends)

**Relationships:**
- Has one `DateRange`
- Has one `WLEDSceneConfig`
- Has one `HueSceneConfig`

---

### 2. DateRange

Represents the time period when a holiday's lighting should be active.

**Attributes:**
- `start_date` (date or template): First day of holiday lighting
- `end_date` (date or template): Last day of holiday lighting
- `calculation_method` (enum): "fixed_date", "input_datetime", "template_calculation"

**For Fixed Dates:**
- `month` (integer): 1-12
- `day` (integer): 1-31

**For Variable Dates (Diwali):**
- `input_datetime_start` (entity_id): Reference to `input_datetime` entity
- `input_datetime_end` (entity_id): Reference to `input_datetime` entity

**For Calculated Dates (Thanksgiving):**
- `template` (string): Jinja2 template that returns boolean

**Validation Rules:**
- `start_date` must be before or equal to `end_date`
- Fixed dates must have valid month/day combinations
- Input datetime references must point to valid entities
- Templates must return boolean values

**Examples:**
```yaml
# Halloween (fixed)
month: 10
day: 31

# Christmas (fixed range)
start_month: 12
start_day: 1
end_month: 12
end_day: 31

# Diwali (variable)
input_datetime_start: input_datetime.diwali_start_date
input_datetime_end: input_datetime.diwali_end_date

# Thanksgiving (calculated)
template: >
  {% set day = now().day %}
  {% set weekday = now().weekday() %}
  {% if now().month == 11 and weekday == 3 %}
    {% set thursday_count = ((day - 1) // 7) + 1 %}
    {{ thursday_count == 4 }}
  {% else %}
    {{ false }}
  {% endif %}
```

---

### 3. WLEDSceneConfig

Configuration for WLED-controlled lights (Spaceship Earth).

**Attributes:**
- `entity_id` (string): WLED light entity (e.g., "light.spaceship_earth")
- `effect` (string): WLED effect name (always "FairyTwinkle" for this feature)
- `color_palette` (ColorPalette): Holiday-specific colors
- `brightness` (integer): 0-255, brightness level
- `intensity` (integer): 0-255, effect intensity
- `speed` (integer): 0-255, effect speed

**Validation Rules:**
- `entity_id` must reference a valid WLED light entity
- `effect` must be a valid WLED effect name
- `brightness`, `intensity`, `speed` must be 0-255
- `color_palette` must have at least one color

**Relationships:**
- Belongs to one `HolidayConfiguration`
- Has one `ColorPalette`
- Controls one `LightEntity`

**Default Values:**
```yaml
effect: "FairyTwinkle"
brightness: 255
intensity: 200
speed: 180
```

---

### 4. HueSceneConfig

Configuration for Philips Hue-controlled lights.

**Attributes:**
- `scene_entity_id` (string): Pre-created Hue scene entity (e.g., "scene.halloween_outdoor")
- `zone_entity_id` (string, optional): Hue zone for group control (e.g., "light.outdoor_landscaping")
- `transition_time` (integer): Transition duration in seconds (0-60)
- `dynamic_mode` (boolean): Enable Hue dynamic palette cycling
- `dynamic_speed` (integer): 0-100, speed of dynamic effect
- `light_entities` (list of string): Individual light entity IDs

**Validation Rules:**
- `scene_entity_id` must reference a valid Hue scene
- `transition_time` must be 0-60 seconds
- `dynamic_speed` must be 0-100 (only relevant if `dynamic_mode` is true)
- If `light_entities` is provided, all must be valid light entities

**Relationships:**
- Belongs to one `HolidayConfiguration`
- Controls multiple `LightEntity` instances

**Default Values:**
```yaml
transition_time: 2
dynamic_mode: false
dynamic_speed: 50
```

**Covered Light Entities:**
```yaml
light_entities:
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
```

---

### 5. ColorPalette

Defines the color scheme for a WLED effect.

**Attributes:**
- `palette_id` (string): Unique identifier (e.g., "halloween_palette")
- `colors` (list of RGBColor): Ordered list of colors in palette
- `primary_color` (RGBColor): Main color for single-color effects

**Validation Rules:**
- Must have at least 1 color
- Each color must have valid RGB values (0-255)

**Examples:**
```yaml
# Halloween
palette_id: halloween_palette
colors:
  - [255, 165, 0]  # Orange
  - [128, 0, 128]  # Purple
primary_color: [255, 165, 0]

# Christmas
palette_id: christmas_palette
colors:
  - [255, 0, 0]    # Red
  - [0, 255, 0]    # Green
  - [255, 255, 255] # White
primary_color: [255, 0, 0]

# Diwali
palette_id: diwali_palette
colors:
  - [255, 215, 0]  # Gold
  - [255, 191, 0]  # Amber
  - [255, 165, 0]  # Orange
primary_color: [255, 215, 0]

# Thanksgiving
palette_id: thanksgiving_palette
colors:
  - [255, 140, 0]  # Dark orange
  - [255, 191, 0]  # Amber
  - [139, 69, 19]  # Brown
primary_color: [255, 140, 0]
```

---

### 6. RGBColor

Represents a color in RGB format.

**Attributes:**
- `red` (integer): 0-255
- `green` (integer): 0-255
- `blue` (integer): 0-255

**Validation Rules:**
- All components must be 0-255

**Representation:**
```yaml
# Array format (used in Home Assistant)
[255, 165, 0]

# Object format (for documentation)
red: 255
green: 165
blue: 0
```

---

### 7. LightEntity

Represents a physical light controlled by the automation.

**Attributes:**
- `entity_id` (string): Home Assistant entity ID (e.g., "light.spaceship_earth")
- `friendly_name` (string): Human-readable name
- `type` (enum): "wled" or "hue"
- `area` (string): Physical location (e.g., "Outdoor Landscaping")
- `availability_status` (enum): "available", "unavailable", "unknown"

**State Attributes (Read-only from HA):**
- `state` (enum): "on", "off", "unavailable"
- `brightness` (integer): Current brightness (0-255)
- `rgb_color` (array): Current RGB color [R, G, B]
- `effect` (string): Current effect (WLED only)

**Validation Rules:**
- `entity_id` must follow HA entity ID format (domain.object_id)
- `type` must match the actual integration type

**Relationships:**
- Belongs to zero or many `HolidayConfiguration` instances
- Can be controlled by one `WLEDSceneConfig` or one `HueSceneConfig`

---

### 8. SunPosition

Represents the current position of the sun (provided by HA sun integration).

**Attributes (Read-only from HA):**
- `state` (enum): "above_horizon", "below_horizon"
- `elevation` (float): Angle above/below horizon in degrees
- `azimuth` (float): Compass direction in degrees
- `next_rising` (datetime): Next sunrise time
- `next_setting` (datetime): Next sunset time
- `next_midnight` (datetime): Next solar midnight

**Usage:**
- Trigger automations at sunset/sunrise
- Condition checks for nighttime operation
- Offset calculations for early/late activation

**Key Triggers:**
- Sunset event: When sun crosses horizon going down
- Sunrise event: When sun crosses horizon going up

---

### 9. SavedSceneState

Represents a snapshot of light states before holiday scene activation.

**Attributes:**
- `scene_id` (string): Unique scene identifier (e.g., "before_halloween_lights")
- `created_at` (datetime): When snapshot was created
- `entity_states` (list of EntityState): Saved state for each light
- `is_persistent` (boolean): Whether scene survives HA restart (always false for created scenes)

**EntityState Sub-structure:**
- `entity_id` (string): Light entity ID
- `state` (string): "on" or "off"
- `attributes` (object): Saved attributes (brightness, color, effect, etc.)

**Validation Rules:**
- `scene_id` must be unique
- Can only contain states for entities that were `available` at snapshot time
- Automatically expires when scene is applied or HA restarts

**Lifecycle:**
1. Created at sunset with `scene.create` + `snapshot_entities`
2. Stored in memory during holiday scene activation
3. Applied at sunrise with `scene.turn_on`
4. Deleted after restoration (optional cleanup)

---

## Entity Relationships

```
HolidayConfiguration (1)
  ├─── DateRange (1)
  ├─── WLEDSceneConfig (0..1)
  │     ├─── ColorPalette (1)
  │     └─── LightEntity (1) [WLED type]
  └─── HueSceneConfig (0..1)
        └─── LightEntity (many) [Hue type]

SunPosition (singleton)
  └─── Used by all HolidayConfiguration automations

SavedSceneState (1 per active holiday)
  └─── EntityState (many)
        └─── References LightEntity
```

---

## Data Flow

### Activation Flow (Sunset)

1. **Sun trigger fires** at sunset
2. **Date evaluation**: Check which `HolidayConfiguration` matches current date
3. **Priority resolution**: If multiple match, select highest priority
4. **State snapshot**: Create `SavedSceneState` with current light states
5. **Scene activation**:
   - Apply `WLEDSceneConfig` to WLED lights
   - Apply `HueSceneConfig` to Hue lights
6. **State persists** until sunrise or manual override

### Deactivation Flow (Sunrise)

1. **Sun trigger fires** at sunrise
2. **Date validation**: Confirm holiday is still active
3. **State restoration**: Apply saved `SavedSceneState`
4. **Cleanup**: Delete temporary scene (optional)

### Edge Case: HA Restart During Active Holiday

1. **Holiday scene remains active** (lights keep current state)
2. **SavedSceneState is lost** (not persistent)
3. **At next sunrise**: Holiday scene deactivates but cannot restore previous state
4. **Result**: Lights remain in holiday colors until manual intervention or next automation cycle

---

## Configuration Schema

### Holiday Configuration YAML Structure

```yaml
# Stored in: config/packages/holiday_lights/

holidays:
  halloween:
    priority: 1
    date:
      type: fixed
      month: 10
      day: 31
    wled:
      entity_id: light.spaceship_earth
      effect: FairyTwinkle
      primary_color: [255, 165, 0]  # Orange
      brightness: 255
      intensity: 200
      speed: 180
    hue:
      scene_entity_id: scene.halloween_outdoor
      transition_time: 2
      light_entities:
        - light.hue_calla_bollard_1
        # ... (all 12 Hue lights)
  
  christmas:
    priority: 3
    date:
      type: fixed_range
      start_month: 12
      start_day: 1
      end_month: 12
      end_day: 31
    wled:
      entity_id: light.spaceship_earth
      effect: FairyTwinkle
      primary_color: [255, 0, 0]  # Red
      brightness: 255
    hue:
      scene_entity_id: scene.christmas_outdoor
      dynamic_mode: true
      dynamic_speed: 50
  
  diwali:
    priority: 2
    date:
      type: variable
      input_datetime_start: input_datetime.diwali_start_date
      input_datetime_end: input_datetime.diwali_end_date
    wled:
      entity_id: light.spaceship_earth
      effect: FairyTwinkle
      primary_color: [255, 215, 0]  # Gold
    hue:
      scene_entity_id: scene.diwali_outdoor
  
  thanksgiving:
    priority: 4
    date:
      type: calculated
      template: >
        {% set day = now().day %}
        {% set weekday = now().weekday() %}
        {% if now().month == 11 and weekday == 3 %}
          {% set thursday_count = ((day - 1) // 7) + 1 %}
          {{ thursday_count == 4 }}
        {% else %}
          {{ false }}
        {% endif %}
    wled:
      entity_id: light.spaceship_earth
      effect: FairyTwinkle
      primary_color: [255, 140, 0]  # Dark orange
    hue:
      scene_entity_id: scene.thanksgiving_outdoor
```

---

## Input Helpers Required

### For Variable Dates (Diwali)

```yaml
input_datetime:
  diwali_start_date:
    name: Diwali Start Date
    has_date: true
    has_time: false
    icon: mdi:calendar-star
  
  diwali_end_date:
    name: Diwali End Date
    has_date: true
    has_time: false
    icon: mdi:calendar-star
```

### For Tracking (Optional)

```yaml
input_boolean:
  holiday_lights_active:
    name: Holiday Lights Active
    icon: mdi:string-lights
    initial: false
```

---

## State Storage

### Temporary Scenes (Created at Runtime)

- `scene.before_halloween_lights`
- `scene.before_christmas_lights`
- `scene.before_diwali_lights`
- `scene.before_thanksgiving_lights`

**Properties:**
- Created with `scene.create` service
- Not persistent across HA restarts
- Deleted after restoration (optional)
- Contain snapshot of 13 light entity states

---

## Performance Considerations

### Entity Count
- **Holiday configurations**: 4
- **Light entities**: 13 (1 WLED + 12 Hue)
- **Input helpers**: 2-3
- **Temporary scenes**: 1 active at a time
- **Automations**: 8-10 (2-3 per holiday)

### State Change Frequency
- **Sunset trigger**: Once per day
- **Sunrise trigger**: Once per day
- **Date checks**: Every automation trigger (negligible CPU)
- **Scene snapshots**: Once per day

### Memory Usage
- **Temporary scene storage**: ~2KB per scene
- **Automation state**: ~1KB per automation
- **Total estimated**: <50KB additional memory

---

## Validation Rules Summary

1. **Holiday Configuration**
   - Each holiday must have unique ID and priority
   - Date configuration must be valid for date type
   - At least one scene config (WLED or Hue) required

2. **Date Ranges**
   - Fixed dates must be valid calendar dates
   - Variable date inputs must reference existing helpers
   - Calculated templates must return boolean

3. **Scene Configurations**
   - Entity references must point to existing entities
   - Numeric values must be within valid ranges
   - Scene entity IDs must reference pre-created scenes

4. **State Restoration**
   - Only snapshot entities that are available
   - Handle missing saved scenes gracefully
   - Use continue_on_error for restoration

---

**Document Version**: 1.0  
**Last Updated**: 2025-11-03  
**Status**: Complete
