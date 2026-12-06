-- Dolby playback DSP is eligible only on the exact built-in speaker route.
cutils = require ("common-utils")
log = Log.open_topic ("s-dax-route")

local ALSA_CARD_NAME = "alsa_card.pci-0000_00_1f.3"
local ALSA_SINK_NAME = "alsa_output.pci-0000_00_1f.3.analog-stereo"
local ENABLE_SETTING = "dax.speaker.enabled"

local metadata_filters_om = ObjectManager {
  Interest {
    type = "metadata",
    Constraint { "metadata.name", "=", "filters" },
  }
}

local metadata_default_om = ObjectManager {
  Interest {
    type = "metadata",
    Constraint { "metadata.name", "=", "default" },
  }
}

local speaker_node_om = ObjectManager {
  Interest {
    type = "node",
    Constraint { "node.name", "=", "effect_input.Dolby_Speaker" },
  }
}

local hp_node_om = ObjectManager {
  Interest {
    type = "node",
    Constraint { "node.name", "=", "effect_input.Dolby_Headphones" },
  }
}

local hp_playback_om = ObjectManager {
  Interest {
    type = "node",
    Constraint { "node.name", "=", "effect_output.Dolby_Headphones" },
  }
}

local spk_playback_om = ObjectManager {
  Interest {
    type = "node",
    Constraint { "node.name", "=", "effect_output.Dolby_Speaker" },
  }
}

local alsa_device_om = ObjectManager {
  Interest {
    type = "device",
    Constraint { "device.name", "=", ALSA_CARD_NAME },
  }
}

local bt_sink_om = ObjectManager {
  Interest {
    type = "node",
    Constraint { "media.class", "=", "Audio/Sink" },
    Constraint { "device.api", "=", "bluez5" },
  }
}

local function getActiveOutputRoute(device)
  for p in device:iterate_params("Route") do
    local route = cutils.parseParam(p, "Route")
    if route and route.direction == "Output" then
      return route.name
    end
  end
  return nil
end

local function getDefaultSinkName(meta)
  if not meta then return nil end
  local val = meta:find(0, "default.audio.sink")
  if val then
    local j = Json.Raw(val)
    if j:is_object() then
      local obj = j:parse()
      return obj["name"]
    end
  end
  return nil
end

local function setIfChanged(meta, id, key, kind, value)
  if id and meta:find(id, key) ~= value then
    meta:set(id, key, kind, value)
  end
end

local function syncFilterStates()
  local filters = metadata_filters_om:lookup()
  if not filters then return end
  local defaults = metadata_default_om:lookup()
  local dev = alsa_device_om:lookup()
  local sink = getDefaultSinkName(defaults)
  local route = dev and getActiveOutputRoute(dev) or nil
  local enabled = Settings.get_boolean(ENABLE_SETTING) == true
  local internal = sink == ALSA_SINK_NAME and route == "analog-output-speaker"

  -- External and unknown outputs never receive either Dolby filter.
  local hp = hp_node_om:lookup()
  if hp then
    setIfChanged(filters, hp["bound-id"], "filter.smart.disabled", "Spa:String:JSON", "true")
    setIfChanged(filters, hp["bound-id"], "filter.smart.targetable", "Spa:String:JSON", "false")
  end
  local spk = speaker_node_om:lookup()
  if spk then
    local id = spk["bound-id"]
    setIfChanged(filters, id, "filter.smart.user_disabled", "Spa:String:JSON", tostring(not enabled))
    setIfChanged(filters, id, "filter.smart.disabled", "Spa:String:JSON", tostring(not (internal and enabled)))
  end
  local playback = spk_playback_om:lookup()
  if playback and defaults then
    setIfChanged(defaults, playback["bound-id"], "target.object", "Spa:String", ALSA_SINK_NAME)
  end
end

local function watchDevice(dev)
  if dev then
    dev:connect("params-changed", function(d, param_name)
      if param_name == "Route" then syncFilterStates() end
    end)
  end
  syncFilterStates()
end
alsa_device_om:connect("installed", function() watchDevice(alsa_device_om:lookup()) end)
alsa_device_om:connect("object-added", function(om, dev) watchDevice(dev) end)
alsa_device_om:connect("object-removed", function() syncFilterStates() end)

Settings.subscribe(ENABLE_SETTING, function() syncFilterStates() end)

speaker_node_om:connect("installed", function() syncFilterStates() end)
speaker_node_om:connect("object-added", function() syncFilterStates() end)
speaker_node_om:connect("object-removed", function() syncFilterStates() end)

hp_node_om:connect("installed", function() syncFilterStates() end)
hp_node_om:connect("object-added", function() syncFilterStates() end)
hp_node_om:connect("object-removed", function() syncFilterStates() end)

hp_playback_om:connect("installed", function() syncFilterStates() end)
hp_playback_om:connect("object-added", function() syncFilterStates() end)
hp_playback_om:connect("object-removed", function() syncFilterStates() end)

spk_playback_om:connect("installed", function() syncFilterStates() end)
spk_playback_om:connect("object-added", function() syncFilterStates() end)
spk_playback_om:connect("object-removed", function() syncFilterStates() end)

bt_sink_om:connect("installed", function() syncFilterStates() end)
bt_sink_om:connect("object-added", function() syncFilterStates() end)
bt_sink_om:connect("object-removed", function() syncFilterStates() end)

metadata_filters_om:connect("installed", function()
  local meta = metadata_filters_om:lookup()
  if meta then
    meta:connect("changed", function(m, subject, key, type, value)
      if key == "filter.smart.disabled" or key == "filter.smart.user_disabled" or key == "filter.smart.targetable" then
        syncFilterStates()
      end
    end)
    syncFilterStates()
  end
end)
metadata_default_om:connect("installed", function()
  local meta = metadata_default_om:lookup()
  if meta then
    meta:connect("changed", function(m, subject, key, type, value)
      if key == "default.audio.sink" then
        syncFilterStates()
      end
    end)
    syncFilterStates()
  end
end)

alsa_device_om:activate()
speaker_node_om:activate()
hp_node_om:activate()
hp_playback_om:activate()
spk_playback_om:activate()
bt_sink_om:activate()
metadata_filters_om:activate()
metadata_default_om:activate()
