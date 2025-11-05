# Implementation Plan: Holiday Light Scenes Automation

**Branch**: `001-holiday-light-scenes` | **Date**: 2025-11-03 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-holiday-light-scenes/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Create Home Assistant automations that automatically display holiday-themed lighting scenes on outdoor Philips Hue and WLED lights during specific holidays (Halloween, Christmas, Diwali, Thanksgiving). The system uses WLED's FairyTwinkle effect with holiday-specific color palettes for the Spaceship Earth light and coordinated Hue scenes for outdoor landscape lights. Automations trigger based on sun position (below horizon) and current date, ensuring lights activate only at night and restore to previous state at sunrise.

## Technical Context

**Language/Version**: YAML (Home Assistant Automation configuration) + Python 3.11+ (for custom components if needed)  
**Primary Dependencies**: Home Assistant Core 2024.1+, WLED integration, Philips Hue integration, Sun integration  
**Storage**: Home Assistant configuration files (.yaml), state persistence via Home Assistant database  
**Testing**: Home Assistant automation testing framework, manual validation with date/time simulation  
**Target Platform**: Home Assistant OS/Supervised/Container/Core on Linux/Docker  
**Project Type**: Home Assistant configuration (automation definitions)  
**Performance Goals**: Automation execution within 30 seconds of trigger conditions, scene transitions <2 seconds  
**Constraints**: Must not interfere with manual light control, must handle unavailable entities gracefully, <100ms processing time per trigger  
**Scale/Scope**: 13 light entities, 4 holiday configurations, ~10 automation definitions

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Status**: ⚠️ Constitution template not yet populated - skipping gate validation until project constitution is defined.

**Note**: This is the first feature in the repository. Once the project constitution is established, future features will be validated against its principles.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
config/
├── automations/
│   ├── holiday_lighting.yaml      # Main holiday automation definitions
│   └── helpers/
│       └── holiday_scenes.yaml    # Scene definitions and helper entities
├── packages/
│   └── holiday_lights/
│       ├── automations.yaml       # Packaged automation configuration
│       ├── scripts.yaml           # Reusable scene activation scripts
│       └── input_datetime.yaml    # Date configuration for Diwali
└── configuration.yaml             # Main Home Assistant configuration

# Optional: Custom components (if needed for advanced functionality)
custom_components/
└── holiday_lighting/
    ├── __init__.py
    ├── manifest.json
    └── const.py

tests/
└── automations/
    └── test_holiday_lighting.py   # Automation validation tests
```

**Structure Decision**: Using Home Assistant's standard configuration structure with automations defined in YAML files. The project follows HA's package pattern for modular organization of related automations, scripts, and helper entities. Custom components will only be created if native YAML automations cannot support required functionality (e.g., complex date calculations for Diwali).

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No constitution violations - this is the first feature in the repository and no constitution has been established yet. Once a project constitution is defined, future features will be evaluated against it.

---

## Phase Completion Summary

### Phase 0: Research ✅ COMPLETE

**Generated**: `research.md`

**Key Decisions Made**:
1. **WLED FairyTwinkle**: Use `light.turn_on` with `effect` and `rgb_color` parameters
2. **Hue Scenes**: Pre-create in Hue app, activate via `scene.turn_on` or `hue.activate_scene`
3. **Sun Triggers**: Use `trigger: sun` with `event: sunset/sunrise` for reliability
4. **Holiday Detection**: Template conditions for fixed dates, `input_datetime` for Diwali
5. **State Restoration**: Use `scene.create` with `snapshot_entities` for save/restore

**OpenHue API Reference**: Documented use of OpenHue API specification (https://www.openhue.io/api) for understanding Philips Hue CLIP API, though Home Assistant integration provides necessary abstraction.

---

### Phase 1: Design & Contracts ✅ COMPLETE

**Generated**:
- `data-model.md` - Entity definitions and relationships
- `contracts/automation_interfaces.md` - Automation behavior contracts
- `quickstart.md` - Setup and usage guide
- `.github/copilot-instructions.md` - Agent context file

**Data Model Highlights**:
- 9 core entity types defined
- 4 holiday configurations (Halloween, Christmas, Diwali, Thanksgiving)
- 13 light entities (1 WLED + 12 Hue)
- Configuration schema with YAML examples
- State management and lifecycle documentation

**Contracts Defined**:
- 3 automation contracts (activation, deactivation, override detection)
- 5 Home Assistant service contracts
- 2 template contracts for date logic and entity filtering
- Integration requirements for WLED, Hue, and Sun
- Performance SLAs and error handling specifications

**Quickstart Guide**:
- Step-by-step setup (30-45 minutes)
- Scene creation instructions
- Testing procedures
- Troubleshooting guide
- Customization options

**Agent Context**:
- Updated GitHub Copilot instructions with:
  - Technologies: YAML, Python 3.11+, Home Assistant Core 2024.1+
  - Dependencies: WLED, Philips Hue, Sun integrations
  - Project structure for HA configuration
  - OpenHue API reference

---

## Next Steps

**Phase 2: Tasks** (Not part of `/speckit.plan` command)
- Run `/speckit.tasks` to generate task breakdown
- Tasks will be organized by user story (P1-P4)
- Each holiday can be implemented independently

**Implementation Readiness**:
✅ Technical decisions finalized
✅ Architecture documented
✅ API contracts defined
✅ Setup guide created
✅ Agent context updated

**Ready to proceed with implementation!**
