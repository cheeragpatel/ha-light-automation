#!/bin/bash
# Deployment script for Holiday Light Automation

set -e

HOST="hassio@homeassistant.local"
LOCAL_PATH="config/packages/holiday_lights"

echo "=== Holiday Light Automation Deployment ==="
echo ""

# Method 1: Use the Home Assistant File Editor add-on
echo "📝 MANUAL DEPLOYMENT VIA FILE EDITOR:"
echo ""
echo "1. Open Home Assistant → Settings → Add-ons → File Editor"
echo "2. Navigate to /config/packages/"
echo "3. Create folder: holiday_lights"
echo "4. Copy the following files from this directory:"
echo "   - $LOCAL_PATH/scripts.yaml → /config/packages/holiday_lights/scripts.yaml"
echo "   - $LOCAL_PATH/holiday_scene_integration.yaml → /config/packages/holiday_lights/holiday_scene_integration.yaml"
echo ""
echo "5. Restart Home Assistant: Settings → System → Restart"
echo ""

# Method 2: Print file contents for manual copy-paste
echo "📋 OR COPY-PASTE THE FILES:"
echo ""
echo "--- File 1: /config/packages/holiday_lights/scripts.yaml ---"
cat "$LOCAL_PATH/scripts.yaml"
echo ""
echo ""
echo "--- File 2: /config/packages/holiday_lights/holiday_scene_integration.yaml ---"
cat "$LOCAL_PATH/holiday_scene_integration.yaml"
echo ""
echo ""

# Check if packages are enabled
echo "🔍 Verify packages configuration:"
echo "Check /config/configuration.yaml contains:"
echo ""
echo "homeassistant:"
echo "  packages: !include_dir_named packages"
echo ""

# Post-deployment steps
echo "✅ POST-DEPLOYMENT:"
echo "1. Set Diwali dates: Settings → Devices & Services → Helpers"
echo "   - Create input_datetime.diwali_start_date"
echo "   - Create input_datetime.diwali_end_date"
echo ""
echo "2. Test the automations:"
echo "   - Developer Tools → Services"
echo "   - Call: automation.trigger"
echo "   - Target: automation.holiday_outdoor_lights_sunset"
echo ""
