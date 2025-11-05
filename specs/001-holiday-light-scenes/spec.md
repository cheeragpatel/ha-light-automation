# Feature Specification: Holiday Light Scenes Automation

**Feature Branch**: `001-holiday-light-scenes`  
**Created**: 2025-11-03  
**Status**: Draft  
**Input**: User description: "create home assistant automations for phillips hue and wled lights to show scenes during specific holidays use the openhue api spec and wled to create dynamic animated scenes based on the holidays, use diwali, halloween, thanksgiving and christmas as examples, the automation should only apply at night by using the sun.horizion parameter in homeassistant, pull the spaceship-earth and hue outdoor lights entities via the homeassistant mcp"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Automatic Halloween Lighting (Priority: P1)

When Halloween arrives, homeowners want their outdoor lights to automatically display spooky orange and purple colors at night without manual intervention. The lights should create an engaging atmosphere for trick-or-treaters and neighbors.

**Why this priority**: Halloween is a widely celebrated holiday with strong visual traditions, making it an ideal first implementation to demonstrate the automation's value and validate the technical approach.

**Independent Test**: Can be fully tested by setting the system date to October 31st, waiting for sunset, and verifying that the Spaceship Earth and Hue outdoor lights display orange and purple animated scenes. Lights should return to normal at sunrise.

**Acceptance Scenarios**:

1. **Given** it is October 31st and the sun is below the horizon, **When** the automation runs, **Then** Spaceship Earth displays orange and purple FairyTwinkle effect and all Hue outdoor lights display coordinated orange and purple scenes
2. **Given** Halloween lighting is active, **When** sunrise occurs, **Then** all holiday lighting turns off and lights return to their previous state
3. **Given** it is October 31st but daytime, **When** the automation checks time, **Then** no holiday lighting is activated

---

### User Story 2 - Christmas Light Display (Priority: P2)

During the Christmas season (December 1st through December 31st), homeowners want festive red, green, and white animated scenes displayed on their outdoor lights each night.

**Why this priority**: Christmas is the longest holiday period and has the highest expectations for decorative lighting, making it a high-value feature after validating the system with Halloween.

**Independent Test**: Can be tested independently by setting the system date to any day in December, waiting for sunset, and verifying that festive Christmas colors and animations appear on all outdoor lights. The system should work throughout the entire month.

**Acceptance Scenarios**:

1. **Given** it is any day in December and the sun is below the horizon, **When** the automation runs, **Then** Spaceship Earth displays red, green, and white FairyTwinkle effect and Hue outdoor lights display coordinated Christmas-themed scenes
2. **Given** Christmas lighting is active, **When** sunrise occurs, **Then** all holiday lighting transitions off smoothly
3. **Given** it is January 1st, **When** the automation checks the date, **Then** Christmas scenes are no longer activated

---

### User Story 3 - Diwali Festival Lighting (Priority: P3)

During Diwali (Festival of Lights), homeowners want warm golden, amber, and multicolor animated scenes that represent traditional Diya lamps and celebration.

**Why this priority**: Diwali is an important cultural celebration that demonstrates the system's flexibility to support diverse holidays beyond Western traditions.

**Independent Test**: Can be tested by setting the system date to Diwali (dates vary annually, typically October/November), waiting for sunset, and verifying warm, festive colors appear on outdoor lights.

**Acceptance Scenarios**:

1. **Given** it is Diwali and the sun is below the horizon, **When** the automation runs, **Then** Spaceship Earth displays warm golden, amber, and multicolor FairyTwinkle effect and Hue outdoor lights display coordinated warm festive scenes
2. **Given** Diwali spans multiple days (typically 5 days), **When** any of those nights occur, **Then** the lighting remains consistent across all celebration days
3. **Given** Diwali lighting is active, **When** sunrise occurs, **Then** lights return to normal state

---

### User Story 4 - Thanksgiving Autumn Display (Priority: P4)

On Thanksgiving Day, homeowners want warm autumn colors (orange, amber, brown tones) displayed on outdoor lights to complement fall decorations.

**Why this priority**: Thanksgiving has lower lighting tradition expectations compared to Halloween and Christmas but still adds value for completeness.

**Independent Test**: Can be tested by setting the system date to the fourth Thursday of November, waiting for sunset, and verifying warm autumn tones appear on outdoor lights.

**Acceptance Scenarios**:

1. **Given** it is Thanksgiving Day and the sun is below the horizon, **When** the automation runs, **Then** Spaceship Earth displays warm autumn-colored FairyTwinkle effect and Hue outdoor lights display coordinated autumn scenes
2. **Given** Thanksgiving lighting is active, **When** sunrise occurs, **Then** lights return to normal state
3. **Given** it is the day after Thanksgiving, **When** the automation checks date, **Then** Thanksgiving scenes are no longer activated

---

### Edge Cases

- What happens when the Home Assistant server is restarted during an active holiday scene at night?
- How does the system handle overlapping holidays (e.g., if Diwali falls on Halloween)?
- What happens if the sun elevation data is temporarily unavailable?
- How does the system behave during daylight saving time transitions?
- What happens if individual light entities are unavailable or offline when the automation triggers?
- How does the system handle manual overrides (user manually changing lights during a holiday scene)?
- What happens when lights are already off due to "away mode" or other automations?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST automatically activate holiday-specific lighting scenes based on the current date
- **FR-002**: System MUST only activate holiday lighting when the sun is below the horizon (nighttime)
- **FR-003**: System MUST deactivate holiday lighting at sunrise
- **FR-004**: System MUST control the Spaceship Earth light entity for all holiday scenes
- **FR-005**: System MUST control all Hue outdoor light entities (Hue Calla bollards 1-5, Hue outdoor spots 1-6, and Garage lights 1-2) for all holiday scenes
- **FR-006**: System MUST support Halloween scenes using FairyTwinkle effect with orange and purple color palette
- **FR-007**: System MUST support Christmas scenes using FairyTwinkle effect with red, green, and white color palette throughout December
- **FR-008**: System MUST support Diwali scenes using FairyTwinkle effect with warm golden, amber, and multicolor palette
- **FR-009**: System MUST support Thanksgiving scenes using FairyTwinkle effect with warm autumn-colored palette
- **FR-010**: System MUST restore lights to their previous state when holiday scenes end at sunrise
- **FR-011**: System MUST use FairyTwinkle animation pattern with holiday-specific color palettes for WLED lights (not static colors)
- **FR-012**: System MUST handle date transitions correctly (e.g., automatically switching from one holiday to another)
- **FR-013**: System MUST prioritize holidays when dates overlap (precedence order: Halloween > Diwali > Christmas > Thanksgiving)
- **FR-014**: System MUST retrieve light entities through the Home Assistant integration
- **FR-015**: System MUST handle unavailable or offline lights gracefully without failing the entire automation

### Key Entities

- **Holiday Scene**: Represents a collection of holiday-specific color palettes applied to FairyTwinkle animation pattern, with timing rules for specific holidays (Halloween, Christmas, Diwali, Thanksgiving)
- **Light Entity**: Represents individual controllable lights (Spaceship Earth, Hue Calla bollards, Hue outdoor spots, Garage lights) with properties for color, brightness, and animation
- **Sun Position**: Represents the current position of the sun relative to the horizon, used to determine nighttime activation
- **Date Range**: Represents the active period for each holiday (single day or multi-day span)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Homeowners do not need to manually activate holiday lighting scenes - automation occurs within 5 minutes of sunset on applicable holidays
- **SC-002**: Holiday scenes remain active throughout the night until sunrise without interruption or manual intervention
- **SC-003**: All configured outdoor lights (13 total: Spaceship Earth + 5 Calla bollards + 6 outdoor spots + 2 garage lights) display coordinated holiday scenes when activated
- **SC-004**: Lights return to their normal state within 5 minutes of sunrise
- **SC-005**: System correctly identifies and activates appropriate scenes for at least 4 different holidays (Halloween, Christmas, Diwali, Thanksgiving) throughout the year
- **SC-006**: Holiday lighting only activates at night (sun below horizon), never during daytime hours
- **SC-007**: FairyTwinkle animations run smoothly without visible flickering or delays perceptible to observers

## Assumptions

- Home Assistant is properly configured and running 24/7
- All light entities are correctly integrated with Home Assistant
- Sun elevation tracking is configured in Home Assistant for the correct geographic location
- Philips Hue bridge and WLED controllers are properly connected and responsive
- WLED firmware supports FairyTwinkle effect (available in WLED v0.13.0+)
- Spaceship Earth is a WLED-controlled light entity
- System clock/date is accurate and timezone-configured correctly
- Diwali dates will need to be manually updated annually or sourced from a calendar integration
- Users want the entire Christmas season (December 1-31) illuminated, not just December 25th
