# Tasks: Holiday Light Scenes Automation

**Feature Branch**: `001-holiday-light-scenes`  
**Date**: 2025-11-03  
**Input**: Design documents from `/specs/001-holiday-light-scenes/`

---

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and Home Assistant configuration structure

- [X] T001 Create Home Assistant package directory structure at config/packages/holiday_lights/
- [X] T002 Create input_datetime helpers for Diwali dates (input_datetime.diwali_start_date, input_datetime.diwali_end_date)
- [ ] T003 Verify WLED integration configured and light.spaceship_earth entity exists
- [ ] T004 Verify Philips Hue integration configured and all 12 Hue light entities exist
- [ ] T005 Verify sun.sun integration entity exists

---

## Phase 2: Foundational (Hue Scenes - BLOCKING)

**Purpose**: Pre-create Hue scenes in Hue mobile app that ALL user stories depend on

**⚠️ CRITICAL**: ALL user stories require these scenes - must complete before ANY holiday automation

- [ ] T006 Create Halloween scene in Hue app named "Halloween Outdoor" with orange/purple colors for 12 lights
- [ ] T007 Create Christmas scene in Hue app named "Christmas Outdoor" with red/green/white colors for 12 lights
- [ ] T008 Create Diwali scene in Hue app named "Diwali Outdoor" with golden/amber colors for 12 lights
- [ ] T009 Create Thanksgiving scene in Hue app named "Thanksgiving Outdoor" with autumn colors for 12 lights
- [ ] T010 Verify all 4 Hue scene entities imported in Home Assistant (scene.halloween_outdoor, scene.christmas_outdoor, scene.diwali_outdoor, scene.thanksgiving_outdoor)

**Checkpoint**: Foundation ready - all Hue scenes exist and are importable by Home Assistant

---

## Phase 3: User Story 1 - Automatic Halloween Lighting (Priority: P1) 🎯 MVP

**Goal**: Automatically display spooky orange and purple colors on outdoor lights on Halloween night without manual intervention

**Independent Test**: Set system date to October 31st, trigger sunset automation manually, verify Spaceship Earth displays orange FairyTwinkle effect and all Hue lights display Halloween scene, then trigger sunrise automation and verify lights return to previous state

### Implementation for User Story 1

- [X] T011 [P] [US1] Create Halloween sunset activation automation in config/packages/holiday_lights/automations.yaml with sun trigger (sunset), date condition (Oct 31), and scene.create for state snapshot
- [X] T012 [P] [US1] Add WLED FairyTwinkle activation for light.spaceship_earth with orange color [255, 165, 0] in Halloween sunset automation
- [X] T013 [P] [US1] Add Hue scene activation for scene.halloween_outdoor in Halloween sunset automation
- [X] T014 [P] [US1] Add WLED intensity (200) and speed (180) configuration for Halloween effect in automation
- [X] T015 [P] [US1] Create Halloween sunrise deactivation automation in config/packages/holiday_lights/automations.yaml with sun trigger (sunrise), date condition (Oct 31), and scene restoration
- [X] T016 [US1] Add available entity filtering template to Halloween sunset automation snapshot
- [X] T017 [US1] Add error handling (continue_on_error) to Halloween sunrise restoration
- [ ] T018 [US1] Test Halloween automation with manual trigger, verify all 13 lights (1 WLED + 12 Hue) coordinate correctly
- [ ] T019 [US1] Test Halloween sunrise restoration, verify lights return to previous state

**Checkpoint**: Halloween automation fully functional - can be tested independently on October 31st

---

## Phase 4: User Story 2 - Christmas Light Display (Priority: P2)

**Goal**: Display festive red, green, and white animated scenes on outdoor lights throughout December

**Independent Test**: Set system date to any day in December, trigger sunset automation, verify Christmas colors appear on all lights for entire month, trigger sunrise and verify restoration

### Implementation for User Story 2

- [X] T020 [P] [US2] Create Christmas sunset activation automation in config/packages/holiday_lights/automations.yaml with sun trigger (sunset), date condition (month == 12), and scene.create for state snapshot
- [X] T021 [P] [US2] Add WLED FairyTwinkle activation for light.spaceship_earth with red color [255, 0, 0] in Christmas sunset automation
- [X] T022 [P] [US2] Add Hue scene activation for scene.christmas_outdoor with dynamic mode enabled in Christmas sunset automation
- [X] T023 [P] [US2] Add WLED intensity (200) and speed (180) configuration for Christmas effect in automation
- [X] T024 [P] [US2] Create Christmas sunrise deactivation automation in config/packages/holiday_lights/automations.yaml with sun trigger (sunrise), date condition (month == 12), and scene restoration
- [X] T025 [US2] Add available entity filtering template to Christmas sunset automation snapshot
- [X] T026 [US2] Add error handling (continue_on_error) to Christmas sunrise restoration
- [X] T027 [US2] Add priority condition to Christmas automation to skip if Halloween date matches (priority override)
- [ ] T028 [US2] Test Christmas automation with manual trigger, verify all lights coordinate correctly
- [ ] T029 [US2] Test Christmas works throughout entire December (test multiple dates)

**Checkpoint**: Christmas automation fully functional - can be tested independently throughout December

---

## Phase 5: User Story 3 - Diwali Festival Lighting (Priority: P3)

**Goal**: Display warm golden, amber, and multicolor animated scenes during Diwali festival dates

**Independent Test**: Set Diwali input_datetime helpers to current date range, trigger sunset automation, verify warm festive colors appear on all lights, verify works across multi-day celebration

### Implementation for User Story 3

- [X] T030 [P] [US3] Create Diwali sunset activation automation in config/packages/holiday_lights/automations.yaml with sun trigger (sunset), date condition (input_datetime range check), and scene.create for state snapshot
- [X] T031 [P] [US3] Add template condition to check if current date falls between input_datetime.diwali_start_date and input_datetime.diwali_end_date
- [X] T032 [P] [US3] Add WLED FairyTwinkle activation for light.spaceship_earth with golden color [255, 215, 0] in Diwali sunset automation
- [X] T033 [P] [US3] Add Hue scene activation for scene.diwali_outdoor in Diwali sunset automation
- [X] T034 [P] [US3] Add WLED intensity (200) and speed (180) configuration for Diwali effect in automation
- [X] T035 [P] [US3] Create Diwali sunrise deactivation automation in config/packages/holiday_lights/automations.yaml with sun trigger (sunrise), date range condition, and scene restoration
- [X] T036 [US3] Add available entity filtering template to Diwali sunset automation snapshot
- [X] T037 [US3] Add error handling (continue_on_error) to Diwali sunrise restoration
- [X] T038 [US3] Add priority conditions to Diwali automation to skip if Halloween or higher priority holiday matches
- [ ] T039 [US3] Test Diwali automation with manual trigger using test dates in input_datetime helpers
- [ ] T040 [US3] Test Diwali multi-day celebration (verify works across 5-day date range)

**Checkpoint**: Diwali automation fully functional - can be tested independently with configurable dates

---

## Phase 6: User Story 4 - Thanksgiving Autumn Display (Priority: P4)

**Goal**: Display warm autumn colors on Thanksgiving Day to complement fall decorations

**Independent Test**: Set system date to fourth Thursday of November, trigger sunset automation, verify warm autumn tones appear on all lights, trigger sunrise and verify restoration

### Implementation for User Story 4

- [X] T041 [P] [US4] Create Thanksgiving sunset activation automation in config/packages/holiday_lights/automations.yaml with sun trigger (sunset), date condition (4th Thursday calculation), and scene.create for state snapshot
- [X] T042 [P] [US4] Add Jinja2 template condition to calculate 4th Thursday of November (weekday check + count logic)
- [X] T043 [P] [US4] Add WLED FairyTwinkle activation for light.spaceship_earth with dark orange color [255, 140, 0] in Thanksgiving sunset automation
- [X] T044 [P] [US4] Add Hue scene activation for scene.thanksgiving_outdoor in Thanksgiving sunset automation
- [X] T045 [P] [US4] Add WLED intensity (200) and speed (180) configuration for Thanksgiving effect in automation
- [X] T046 [P] [US4] Create Thanksgiving sunrise deactivation automation in config/packages/holiday_lights/automations.yaml with sun trigger (sunrise), 4th Thursday condition, and scene restoration
- [X] T047 [US4] Add available entity filtering template to Thanksgiving sunset automation snapshot
- [X] T048 [US4] Add error handling (continue_on_error) to Thanksgiving sunrise restoration
- [X] T049 [US4] Add priority conditions to Thanksgiving automation to skip if any higher priority holiday matches
- [ ] T050 [US4] Test Thanksgiving date calculation template in Developer Tools for multiple years
- [ ] T051 [US4] Test Thanksgiving automation with manual trigger on calculated date

**Checkpoint**: Thanksgiving automation fully functional - can be tested independently on 4th Thursday of November

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final validation

- [X] T052 Add comprehensive logging to all automations for debugging (holiday name, triggered time, lights affected)
- [X] T053 [P] Add automation mode: single to all automations to prevent concurrent execution
- [ ] T054 [P] Create optional input_boolean.holiday_lights_active helper for tracking active holiday state
- [ ] T055 Test priority override logic - verify Halloween blocks Diwali if dates overlap
- [ ] T056 Test priority override logic - verify Diwali blocks Christmas if dates overlap in December
- [ ] T057 Test state restoration across Home Assistant restart scenario (document expected behavior)
- [ ] T058 Test graceful handling of unavailable lights during sunset trigger
- [ ] T059 Test graceful handling of unavailable lights during sunrise restoration
- [ ] T060 Validate all automations pass Home Assistant configuration check
- [X] T061 Document entity IDs in config/packages/holiday_lights/README.md
- [X] T062 Create sample configuration for users to copy in config/packages/holiday_lights/example_config.yaml
- [ ] T063 Run complete quickstart.md validation - verify all setup steps work end-to-end
- [ ] T064 Update .github/copilot-instructions.md with final implementation commands

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup (Phase 1) completion - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational (Phase 2) - Halloween scenes must exist
- **User Story 2 (Phase 4)**: Depends on Foundational (Phase 2) - Christmas scenes must exist
- **User Story 3 (Phase 5)**: Depends on Foundational (Phase 2) - Diwali scenes must exist
- **User Story 4 (Phase 6)**: Depends on Foundational (Phase 2) - Thanksgiving scenes must exist
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (Halloween - P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (Christmas - P2)**: Can start after Foundational (Phase 2) - Independent of US1, but should add priority check
- **User Story 3 (Diwali - P3)**: Can start after Foundational (Phase 2) - Independent of US1/US2, but should add priority checks
- **User Story 4 (Thanksgiving - P4)**: Can start after Foundational (Phase 2) - Independent of US1/US2/US3, but should add priority checks

### Within Each User Story

- WLED and Hue scene activation tasks can run in parallel (different services)
- Sunset and sunrise automations can be created in parallel (different automation IDs)
- Intensity/speed configuration must follow WLED activation
- Priority conditions should be added after base automation works
- Testing should happen after all implementation tasks for that story

### Parallel Opportunities

- **Phase 1 Setup**: All verification tasks (T003, T004, T005) can run in parallel
- **Phase 2 Foundational**: All Hue scene creation tasks (T006-T009) can run in parallel (created in Hue app)
- **After Phase 2 completes**: All 4 user stories can be implemented in parallel by different team members
- **Within each User Story**: 
  - Sunset and sunrise automations can be created in parallel
  - WLED and Hue activations can be configured in parallel within same automation
  - Template conditions and error handling can be added in parallel
- **Phase 7 Polish**: All logging tasks, testing tasks, and documentation tasks can run in parallel

---

## Parallel Example: User Story 1 (Halloween)

```bash
# These can all start together after Foundational phase completes:
Task T011: "Create Halloween sunset activation automation"
Task T012: "Add WLED FairyTwinkle activation" (different action in same file)
Task T013: "Add Hue scene activation" (different action in same file)
Task T014: "Add WLED intensity/speed" (different action in same file)
Task T015: "Create Halloween sunrise deactivation automation" (different file)

# These parallelizable tasks add enhancements:
Task T016: "Add entity filtering template" (to sunset automation)
Task T017: "Add error handling" (to sunrise automation)
```

---

## Parallel Example: All User Stories After Foundation

```bash
# Once Phase 2 (Foundational) completes, these can all start together:

Developer A focuses on Phase 3 (US1 - Halloween):
  Tasks T011-T019

Developer B focuses on Phase 4 (US2 - Christmas):
  Tasks T020-T029

Developer C focuses on Phase 5 (US3 - Diwali):
  Tasks T030-T040

Developer D focuses on Phase 6 (US4 - Thanksgiving):
  Tasks T041-T051

# Each developer implements their holiday independently and can test in isolation
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (verify integrations and entities)
2. Complete Phase 2: Foundational (create all 4 Hue scenes in app)
3. Complete Phase 3: User Story 1 (Halloween automation only)
4. **STOP and VALIDATE**: 
   - Test Halloween automation on October 31st (or with date override)
   - Verify 13 lights coordinate correctly
   - Verify state restoration at sunrise
5. Deploy/demo Halloween automation if ready

**Result**: Functional Halloween lighting automation proving the concept works

---

### Incremental Delivery

1. Complete Setup + Foundational → All Hue scenes ready
2. Add User Story 1 (Halloween) → Test independently → Deploy (MVP - 1 holiday working!)
3. Add User Story 2 (Christmas) → Test independently → Deploy (2 holidays working!)
4. Add User Story 3 (Diwali) → Test independently → Deploy (3 holidays working!)
5. Add User Story 4 (Thanksgiving) → Test independently → Deploy (All 4 holidays working!)
6. Add Polish (Phase 7) → Full production-ready system

**Benefit**: Each story adds value without breaking previous holidays. User sees progress after each phase.

---

### Parallel Team Strategy

With multiple developers or sequential work sessions:

1. **Week 1**: Team completes Setup + Foundational together
2. **Week 2** (Once Foundational done):
   - Developer A: Halloween (P1) - Highest priority, complete first
   - Developer B: Christmas (P2) - Can start immediately after Foundation
3. **Week 3**:
   - Developer A: Diwali (P3)
   - Developer B: Thanksgiving (P4)
4. **Week 4**: All developers on Polish phase

**Benefit**: After Foundation, stories can proceed in parallel without blocking each other

---

## Testing Strategy

### Manual Testing Per User Story

Each user story should be tested independently:

1. **Set test date** using Developer Tools or system clock
2. **Manually trigger** sunset automation
3. **Verify expected behavior**:
   - WLED shows correct color and FairyTwinkle effect
   - All 12 Hue lights show coordinated holiday scene
   - State snapshot created (check scene.before_[holiday]_lights entity exists)
4. **Manually trigger** sunrise automation
5. **Verify restoration**:
   - Lights return to previous state with smooth transition
   - No errors in Home Assistant logs

### Date Template Testing

Use Developer Tools → Template to validate date conditions:

```jinja2
# Test Halloween (should return true on Oct 31)
{{ now().month == 10 and now().day == 31 }}

# Test Christmas (should return true in December)
{{ now().month == 12 }}

# Test Diwali (should return true within input_datetime range)
{% set today = now().date() %}
{% set start = states('input_datetime.diwali_start_date') | as_datetime | as_local %}
{% set end = states('input_datetime.diwali_end_date') | as_datetime | as_local %}
{{ start.date() <= today <= end.date() }}

# Test Thanksgiving (should return true on 4th Thursday of November)
{% set day = now().day %}
{% set weekday = now().weekday() %}
{% if now().month == 11 and weekday == 3 %}
  {% set thursday_count = ((day - 1) // 7) + 1 %}
  {{ thursday_count == 4 }}
{% else %}
  {{ false }}
{% endif %}
```

### Priority Override Testing

Test that priority system works:

1. Set Diwali dates to include October 31st
2. Verify Halloween automation runs (priority 1 beats priority 2)
3. Set Diwali dates to include December dates
4. Verify Christmas automation runs (priority 3 loses to priority 2)

---

## Notes

- **[P] tasks**: Can be executed in parallel (different files or independent operations)
- **[US#] label**: Maps task to specific user story for traceability
- **Home Assistant specific**: This is YAML configuration, not traditional code
- **No traditional tests**: Home Assistant automations are tested manually or with automation traces
- **Entity verification**: All tasks assume entities exist and are available
- **Scene creation**: Hue scenes MUST be created in Hue mobile app (cannot be created via YAML)
- **Performance**: WLED effect changes <100ms, Hue scene activation 200-500ms for 12 lights
- **State persistence**: scene.create snapshots do NOT persist across HA restarts (acceptable for overnight use)
- **Commit frequency**: Commit after each user story phase completes and is validated
- **Stop at checkpoints**: Each user story should be independently testable before proceeding

---

## Success Criteria Summary

- ✅ All 4 holidays have working automations (Halloween, Christmas, Diwali, Thanksgiving)
- ✅ Each holiday activates automatically at sunset on correct dates
- ✅ Each holiday deactivates and restores state at sunrise
- ✅ WLED shows FairyTwinkle effect with holiday-specific colors
- ✅ All 12 Hue lights coordinate with appropriate holiday scene
- ✅ Priority system resolves overlapping holidays correctly
- ✅ Unavailable lights handled gracefully without failing automation
- ✅ State restoration works smoothly with 2-3 second transition
- ✅ All automations pass Home Assistant configuration check
- ✅ Quickstart guide validated and accurate

---

**Total Tasks**: 64  
**User Story 1 (Halloween - P1)**: 9 tasks (T011-T019)  
**User Story 2 (Christmas - P2)**: 10 tasks (T020-T029)  
**User Story 3 (Diwali - P3)**: 11 tasks (T030-T040)  
**User Story 4 (Thanksgiving - P4)**: 11 tasks (T041-T051)  
**Setup + Foundation**: 10 tasks (T001-T010)  
**Polish**: 13 tasks (T052-T064)

**Parallel Opportunities**: 
- Phase 1: 3 tasks can run in parallel (T003-T005)
- Phase 2: 4 tasks can run in parallel (T006-T009)
- After Phase 2: All 4 user story phases can run in parallel (41 tasks across 4 stories)
- Phase 7: Up to 10 tasks can run in parallel (documentation, testing, validation)

**MVP Scope**: Phase 1 + Phase 2 + Phase 3 (User Story 1 - Halloween) = 19 tasks total

---

**Document Version**: 1.0  
**Last Updated**: 2025-11-03  
**Status**: Ready for implementation
