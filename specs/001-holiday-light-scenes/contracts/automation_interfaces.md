# Automation Interface Contracts

**Feature**: Holiday Light Scenes Automation  
**Branch**: `001-holiday-light-scenes`  
**Date**: 2025-11-03

---

## Overview

This document defines the "contracts" (interfaces) for Home Assistant automations in this feature. Unlike traditional API contracts, these represent the expected behavior, inputs, outputs, and state transitions for each automation.

---

## Automation Contracts

### 1. Holiday Scene Activation Automation

**Contract ID**: `automation.holiday_scene_activation`

**Purpose**: Activate holiday-specific lighting scenes at sunset based on current date

**Trigger Interface**:
```yaml
trigger:
  platform: sun
  event: sunset
  offset: "00:00:00"  # Configurable offset
```

**Condition Interface**:
```yaml
conditions:
  - holiday_date_matches: boolean  # Template condition for date matching
  - sun_below_horizon: boolean     # Verification sun is actually down
  - lights_available: boolean      # At least one target light is available
```

**Action Interface**:
```yaml
actions:
  1. create_state_snapshot:
      input:
        - entity_list: list[entity_id]
      output:
        - scene_entity_id: string
      error_handling: continue_on_unavailable
  
  2. activate_wled_scene:
      input:
        - entity_id: string
        - effect: string
        - rgb_color: [int, int, int]
        - brightness: int (0-255)
        - intensity: int (0-255)
        - speed: int (0-255)
      output:
        - state_change: success/failure
      timeout: 5 seconds
  
  3. activate_hue_scene:
      input:
        - scene_entity_id: string
        - transition: int (seconds)
        - dynamic: boolean (optional)
      output:
        - state_change: success/failure
      timeout: 10 seconds
```

**Success Criteria**:
- State snapshot created successfully
- WLED light changes to holiday colors within 5 seconds
- Hue scene activates within 10 seconds
- No errors logged in Home Assistant

**Failure Modes**:
- **Snapshot failure**: Continue with activation anyway
- **WLED unavailable**: Log warning, continue with Hue
- **Hue scene missing**: Log error, skip Hue activation
- **All lights unavailable**: Automation completes but logs error

**State Transitions**:
```
Idle → Triggered (sunset occurs)
Triggered → Evaluating (checking conditions)
Evaluating → Activating (conditions pass)
Activating → Active (scene applied)
Evaluating → Skipped (conditions fail)
```

---

### 2. Holiday Scene Deactivation Automation

**Contract ID**: `automation.holiday_scene_deactivation`

**Purpose**: Restore previous light states at sunrise

**Trigger Interface**:
```yaml
trigger:
  platform: sun
  event: sunrise
  offset: "00:00:00"
```

**Condition Interface**:
```yaml
conditions:
  - holiday_date_matches: boolean
  - saved_scene_exists: boolean
  - sun_above_horizon: boolean
```

**Action Interface**:
```yaml
actions:
  1. restore_state_snapshot:
      input:
        - scene_entity_id: string
        - transition: int (seconds)
      output:
        - restoration_success: boolean
      error_handling: continue_on_error
  
  2. cleanup_scene (optional):
      input:
        - scene_entity_id: string
      output:
        - deletion_success: boolean
```

**Success Criteria**:
- Saved scene entity exists
- Lights restore to previous states within 5 seconds
- Smooth transition (2-3 seconds)
- Temporary scene cleaned up

**Failure Modes**:
- **Scene doesn't exist**: Skip restoration, log warning
- **Lights unavailable**: Partial restoration, log warnings
- **Cleanup fails**: Log warning but continue

**State Transitions**:
```
Active → Triggered (sunrise occurs)
Triggered → Evaluating (checking conditions)
Evaluating → Restoring (conditions pass)
Restoring → Idle (restoration complete)
Evaluating → Idle (conditions fail, no-op)
```

---

### 3. Manual Override Detection (Optional)

**Contract ID**: `automation.holiday_manual_override_detection`

**Purpose**: Detect when user manually changes lights during holiday scene

**Trigger Interface**:
```yaml
trigger:
  platform: state
  entity_id: light.*  # Monitor all holiday lights
  for: "00:00:05"     # Debounce rapid changes
```

**Condition Interface**:
```yaml
conditions:
  - holiday_scene_active: boolean
  - change_not_from_automation: boolean
```

**Action Interface**:
```yaml
actions:
  1. log_manual_override:
      input:
        - entity_id: string
        - old_state: dict
        - new_state: dict
  
  2. disable_restoration (optional):
      input:
        - flag: input_boolean.holiday_manual_override
      output:
        - flag_state: "on"
```

**Success Criteria**:
- Manual changes detected within 5 seconds
- Override flag set if configured
- Restoration skipped at sunrise if overridden

---

## Service Call Contracts

### Home Assistant Services Used

#### 1. scene.create

**Endpoint**: `scene.create`

**Input Contract**:
```yaml
data:
  scene_id: string             # Required, lowercase with underscores
  snapshot_entities: list      # Required, list of entity IDs or template
```

**Output Contract**:
```yaml
result:
  scene_entity_id: string      # Created scene entity (scene.{scene_id})
  entity_count: int            # Number of entities captured
  timestamp: datetime          # Creation timestamp
```

**Error Conditions**:
- Invalid entity IDs → Skip invalid entities
- All entities unavailable → Create empty scene
- Duplicate scene_id → Overwrite existing

**Performance SLA**:
- Execution time: < 200ms for 13 entities
- Memory usage: ~2KB per scene

---

#### 2. scene.turn_on

**Endpoint**: `scene.turn_on`

**Input Contract**:
```yaml
target:
  entity_id: string            # Scene entity to activate
data:
  transition: int              # Optional, seconds (0-60)
  continue_on_error: boolean   # Optional, default false
```

**Output Contract**:
```yaml
result:
  activated: boolean
  affected_entities: list[string]
  failed_entities: list[string]
```

**Error Conditions**:
- Scene doesn't exist → Error, no-op
- Entities unavailable → Partial activation if continue_on_error
- Invalid transition → Use default (0 seconds)

**Performance SLA**:
- Hue scene: 200-500ms for 12 lights
- State restoration: < 1 second

---

#### 3. light.turn_on (WLED)

**Endpoint**: `light.turn_on`

**Input Contract**:
```yaml
target:
  entity_id: string
data:
  effect: string               # Required for WLED
  rgb_color: [int, int, int]   # Required, 0-255 each
  brightness: int              # Optional, 0-255, default 255
```

**Output Contract**:
```yaml
result:
  state: "on"
  effect: string
  rgb_color: [int, int, int]
  brightness: int
```

**Error Conditions**:
- Invalid effect name → No change, error logged
- Entity unavailable → Error, no-op
- Invalid RGB values → Clamped to 0-255

**Performance SLA**:
- Effect change: < 100ms
- State update: < 200ms

---

#### 4. number.set_value (WLED Intensity/Speed)

**Endpoint**: `number.set_value`

**Input Contract**:
```yaml
target:
  entity_id: string            # number.{light}_intensity or number.{light}_speed
data:
  value: int                   # 0-255
```

**Output Contract**:
```yaml
result:
  new_value: int
  entity_id: string
```

**Error Conditions**:
- Value out of range → Clamped to 0-255
- Entity unavailable → Error, no-op

**Performance SLA**:
- Value change: < 50ms

---

#### 5. hue.activate_scene (Optional Enhanced Control)

**Endpoint**: `hue.activate_scene`

**Input Contract**:
```yaml
target:
  entity_id: string            # Scene entity
data:
  transition: int              # Optional, seconds
  dynamic: boolean             # Optional, enable palette cycling
  speed: int                   # Optional, 0-100, dynamic speed
  brightness: int              # Optional, 0-254, override brightness
```

**Output Contract**:
```yaml
result:
  activated: boolean
  scene_name: string
  affected_lights: int
```

**Error Conditions**:
- Scene doesn't exist → Error
- Invalid brightness → Clamped to 0-254
- Invalid speed → Clamped to 0-100

**Performance SLA**:
- Scene activation: 200-500ms
- Dynamic mode change: < 100ms additional

**OpenHue API Reference**:
- This service maps to the OpenHue API endpoint: `PUT /clip/v2/resource/scene/{sceneId}/recall`
- See: https://www.openhue.io/api for full CLIP API documentation

---

## Template Contracts

### 1. Holiday Date Detection Templates

**Contract**: `template.holiday_date_check`

**Input**:
- `now()` - Current datetime
- Holiday-specific date rules

**Output**:
- Boolean: true if today matches holiday date

**Examples**:

```yaml
# Halloween (October 31st)
value_template: "{{ now().month == 10 and now().day == 31 }}"

# Christmas Season (December 1-31)
value_template: "{{ now().month == 12 }}"

# Thanksgiving (4th Thursday of November)
value_template: >
  {% set day = now().day %}
  {% set weekday = now().weekday() %}
  {% if now().month == 11 and weekday == 3 %}
    {% set thursday_count = ((day - 1) // 7) + 1 %}
    {{ thursday_count == 4 }}
  {% else %}
    {{ false }}
  {% endif %}

# Diwali (Variable dates via input_datetime)
value_template: >
  {% set today = now().date() %}
  {% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
  {% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
  {{ start.date() <= today <= end.date() }}
```

**Validation**:
- Must return boolean
- Should handle edge cases (leap years, month boundaries)
- Must be timezone-aware

---

### 2. Available Entity Filter Template

**Contract**: `template.filter_available_entities`

**Input**:
- List of entity IDs

**Output**:
- Filtered list containing only available entities

**Template**:
```yaml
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

**Validation**:
- Returns empty list if all unavailable (not error)
- Handles missing entities gracefully
- Preserves entity_id format

---

## Integration Contracts

### 1. WLED Integration

**Required Features**:
- Light entity with effect support
- Number entities for intensity/speed control
- Effect list including "FairyTwinkle"
- RGB color support

**State Attributes**:
```yaml
light.spaceship_earth:
  state: "on" | "off" | "unavailable"
  brightness: 0-255
  rgb_color: [0-255, 0-255, 0-255]
  effect: string
  effect_list: list[string]
```

**Required Entities**:
- `light.spaceship_earth` - Main light entity
- `number.spaceship_earth_intensity` - Effect intensity (0-255)
- `number.spaceship_earth_speed` - Effect speed (0-255)

---

### 2. Philips Hue Integration

**Required Features**:
- Scene entities automatically imported from bridge
- Zone/room entities for group control
- Dynamic scene support
- Transition control

**State Attributes**:
```yaml
scene.halloween_outdoor:
  state: sceneID | "unavailable"
  brightness: int (if scene has brightness)
  is_dynamic: boolean
  
light.hue_calla_bollard_1:
  state: "on" | "off" | "unavailable"
  brightness: 0-254
  rgb_color: [0-255, 0-255, 0-255]
  xy_color: [float, float]
  color_temp: int (mireds)
```

**Required Scenes** (Pre-created in Hue app):
- `scene.halloween_outdoor`
- `scene.christmas_outdoor`
- `scene.diwali_outdoor`
- `scene.thanksgiving_outdoor`

**OpenHue API Mapping**:
- Scene entities map to CLIP API resource type "scene"
- Light entities map to CLIP API resource type "light"
- See OpenHue spec for full resource schemas: https://api.redocly.com/registry/bundle/openhue/openhue/v2/openapi.yaml

---

### 3. Sun Integration

**Required Features**:
- Sun entity with above_horizon/below_horizon states
- Sun trigger support for sunset/sunrise
- Elevation attribute
- Next rising/setting attributes

**State Attributes**:
```yaml
sun.sun:
  state: "above_horizon" | "below_horizon"
  elevation: float (degrees)
  azimuth: float (degrees)
  rising: boolean
  next_rising: datetime
  next_setting: datetime
```

---

## Testing Contracts

### 1. Automation Test Interface

**Test Trigger Override**:
```yaml
# For testing without waiting for sunset
triggers:
  - trigger: time
    at: "14:00:00"  # Test at 2pm
```

**Test Condition Override**:
```yaml
# Force date match for testing
conditions:
  - condition: template
    value_template: "{{ true }}"  # Always pass
```

**Validation Checks**:
1. Scene snapshot created: `states.scene.before_holiday_lights` exists
2. WLED changed: `state_attr('light.spaceship_earth', 'effect') == 'FairyTwinkle'`
3. Hue activated: Check light colors match scene
4. Restoration works: Lights return to previous state

---

## Performance Contracts

### Response Time SLAs

| Operation | Expected Time | Maximum Time | Failure Action |
|-----------|---------------|--------------|----------------|
| Snapshot creation | < 200ms | 500ms | Log warning |
| WLED effect change | < 100ms | 1s | Log error |
| Hue scene activation | 200-500ms | 2s | Log error |
| State restoration | < 1s | 3s | Log error |
| Date template eval | < 10ms | 50ms | Use cached |

### Resource Limits

| Resource | Limit | Monitoring |
|----------|-------|------------|
| Memory per scene | 2KB | Not monitored |
| Automation state | 1KB | Not monitored |
| Total added memory | < 50KB | Not monitored |
| CPU per trigger | < 100ms | HA built-in |
| Network requests | < 5 per trigger | Not monitored |

---

## Error Handling Contracts

### Error Severity Levels

**Critical** (Automation fails):
- Template syntax error
- Invalid YAML configuration
- Required entity missing at startup

**Error** (Action fails, logged):
- All lights unavailable
- Scene doesn't exist
- Service call timeout

**Warning** (Partial success):
- Some lights unavailable
- Snapshot creation failed
- Cleanup failed

**Info** (Expected behavior):
- Conditions not met (date doesn't match)
- Manual override detected
- Scene already active

### Recovery Strategies

| Error Type | Recovery Action | User Impact |
|------------|-----------------|-------------|
| Snapshot fails | Continue activation | Cannot restore state |
| WLED unavailable | Activate Hue only | Partial scene |
| Hue scene missing | Log error, skip | WLED only |
| All unavailable | No-op, log error | No scene activation |
| Restoration fails | Leave current state | Manual fix needed |

---

## Version Compatibility

**Home Assistant Core**: 2024.1+ (required for latest Hue/WLED features)
**WLED Firmware**: 0.13.0+ (required for FairyTwinkle effect)
**Hue Bridge**: V2 (required for scenes API)
**OpenHue API**: v0.17+ (reference documentation)

---

**Document Version**: 1.0  
**Last Updated**: 2025-11-03  
**Status**: Complete
