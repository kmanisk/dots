-- Keep ghelper-audio stable. Use WebRTC only for the built-in mic/speaker route.
local lutils = require ("linking-utils")
local cutils = require ("common-utils")
local log = Log.open_topic ("s-micstudio-input")

local MIC = "alsa_input.pci-0000_00_1f.3.analog-stereo"
local SINK = "alsa_output.pci-0000_00_1f.3.analog-stereo"
local CARD = "alsa_card.pci-0000_00_1f.3"
local AEC = "micstudio-aec"
local CAPTURE = "capture.micstudio-aec"
local REFERENCE = "reference.micstudio-aec"
local module
local demand_timer
local load_failed = false

local function physical (props)
  local name = props["node.name"] or ""
  return props["media.class"] == "Audio/Source" and
      props["device.id"] ~= nil and name ~= "ghelper-audio" and
      not name:match ("^bluez_") and props["node.virtual"] ~= "true"
end

local nodes = ObjectManager { Interest { type = "node" } }
local links = ObjectManager { Interest { type = "link" } }
local defaults = ObjectManager {
  Interest { type = "metadata", Constraint { "metadata.name", "=", "default" } }
}
local cards = ObjectManager {
  Interest { type = "device", Constraint { "device.name", "=", CARD } }
}

local function find_node(name)
  return nodes:lookup { type = "node", Constraint { "node.name", "=", name } }
end

local function speaker_route()
  local meta, card = defaults:lookup(), cards:lookup()
  if not meta or not card then return false end
  local value = meta:find(0, "default.audio.sink")
  if not value then return false end
  local json = Json.Raw(value)
  if not json:is_object() or json:parse()["name"] ~= SINK then return false end
  for param in card:iterate_params("Route") do
    local route = cutils.parseParam(param, "Route")
    if route and route.direction == "Output" and route.name == "analog-output-speaker" then
      return true
    end
  end
  return false
end

local function rescan()
  local source = Plugin.find ("standard-event-source")
  if source then source:call ("schedule-rescan", "linking") end
end

local function preferred_is_internal()
  local preferred = Settings.get_string("micstudio.input")
  if preferred == "" or preferred == MIC then return true end
  local node = find_node(preferred)
  return not node or not physical(node.properties)
end

local function has_consumer()
  local source = find_node("ghelper-audio")
  if not source then return false end
  local id = source["bound-id"]
  for link in links:iterate() do
    if (link:get_active_features() & Feature.Proxy.BOUND) ~= 0 then
      local props = link.properties
      if tonumber(props["link.output.node"]) == id then return true end
    end
  end
  return false
end

local function wanted()
  return Settings.get_boolean("micstudio.aec.enabled") == true
      and speaker_route() and preferred_is_internal() and has_consumer()
      and find_node(MIC) ~= nil and find_node(SINK) ~= nil
end

local function linked(output, input)
  local out, inp = find_node(output), find_node(input)
  if not out or not inp then return false end
  for link in links:iterate() do
    local props = link.properties
    if tonumber(props["link.output.node"]) == out["bound-id"]
        and tonumber(props["link.input.node"]) == inp["bound-id"] then
      return true
    end
  end
  return false
end

local function aec_ready()
  return module ~= nil and wanted() and find_node(AEC) ~= nil
      and linked(MIC, CAPTURE) and linked(SINK, REFERENCE)
end

local function sync_aec()
  if wanted() then
    if not module and not load_failed then
      local args = Json.Object {
        ["library.name"] = "aec/libspa-aec-webrtc",
        ["monitor.mode"] = true,
        ["audio.rate"] = 48000,
        ["audio.channels"] = 1,
        ["audio.position"] = Json.Array { "MONO" },
        ["node.latency"] = "480/48000",
        ["aec.args"] = Json.Object {
          ["webrtc.gain_control"] = false,
          ["webrtc.noise_suppression"] = false,
          ["webrtc.high_pass_filter"] = true,
        },
        ["capture.props"] = Json.Object {
          ["node.name"] = CAPTURE, ["target.object"] = MIC,
          ["node.dont-fallback"] = true, ["node.dont-move"] = true,
          ["node.linger"] = true, ["node.passive"] = true,
        },
        ["source.props"] = Json.Object {
          ["node.name"] = AEC,
          ["node.description"] = "MicStudio internal speaker echo cancellation",
          ["media.class"] = "Audio/Source",
          ["priority.session"] = 1, ["node.virtual"] = true,
        },
        ["sink.props"] = Json.Object {
          ["node.name"] = REFERENCE, ["target.object"] = SINK,
          ["node.dont-fallback"] = true, ["node.dont-move"] = true,
          ["node.linger"] = true, ["node.passive"] = true,
        },
      }
      local ok, result = pcall(LocalModule, "libpipewire-module-echo-cancel", args:get_data(), {})
      if ok and result then
        module = result
        log:info("Speaker echo cancellation loaded")
      else
        load_failed = true
        log:warning("AEC module unavailable; retaining physical microphone: " .. tostring(result))
      end
    end
  else
    load_failed = false
    if module then
      local previous = module
      module = nil
      previous:unload()
      log:info("Speaker echo cancellation unloaded")
    end
  end
  rescan()
end

-- Link publication/removal is asynchronous. Coalesce events and inspect
-- the settled graph instead of accessing removed proxies.
local function schedule_demand_check()
  if demand_timer then return end
  demand_timer = Core.timeout_add(150, function()
    demand_timer = nil
    sync_aec()
    return false
  end)
end

SimpleEventHook {
  name = "linking/micstudio-input",
  after = "linking/get-filter-from-target",
  before = "linking/prepare-link",
  interests = {
    EventInterest { Constraint { "event.type", "=", "select-target" } },
  },
  execute = function (event)
    local _, om, _, props, flags = lutils:unwrap_select_target_event (event)
    -- The Dolby smart-filter hook runs before this hook and can otherwise
    -- substitute its pre-processing monitor. AEC must reference the actual
    -- post-DSP hardware sink; do not redirect or fall back to other outputs.
    if props["node.name"] == REFERENCE then
      for candidate in om:iterate { type = "SiLinkable" } do
        if candidate.properties["node.name"] == SINK and lutils.canLink(props, candidate) then
          flags.has_defined_target = true
          flags.has_node_defined_target = true
          flags.can_passthrough = false
          event:set_data("target", candidate)
          return
        end
      end
      event:set_data("target", nil)
      event:stop_processing()
      return
    end
    if props["node.name"] ~= "capture.ghelper-audio" then return end
    local preferred = Settings.get_string ("micstudio.input")
    local selected, best_rank, best_name = nil, -1, ""
    local aec
    for candidate in om:iterate { type = "SiLinkable" } do
      local target_props = candidate.properties
      local name = target_props["node.name"] or ""
      if name == AEC and lutils.canLink(props, candidate) then aec = candidate end
      if physical(target_props) and lutils.canLink(props, candidate) then
        local rank = name == preferred and 3 or
            (name:match ("^alsa_input%.pci%-.*analog") and 2 or 1)
        if rank > best_rank or (rank == best_rank and name < best_name) then
          selected, best_rank, best_name = candidate, rank, name
        end
      end
    end
    -- Only replace the built-in microphone, never a selected USB input.
    -- Missing capture/reference links fail open to the physical microphone.
    if selected and best_name == MIC and aec and aec_ready() then selected = aec end
    if selected then
      flags.has_defined_target = true
      flags.has_node_defined_target = false
      event:set_data ("target", selected)
    else
      event:set_data ("target", nil)
      event:stop_processing ()
    end
  end,
}:register ()

local function watch_card(card)
  if card then
    card:connect("params-changed", function(_, param)
      if param == "Route" then sync_aec() end
    end)
  end
  sync_aec()
end

local function watch_defaults(meta)
  if meta then
    meta:connect("changed", function(_, id, key)
      if id == 0 and key == "default.audio.sink" then sync_aec() end
    end)
  end
  sync_aec()
end

local function node_changed(_, node)
  local p = node.properties
  local name = p["node.name"]
  if name == MIC or name == SINK or physical(p) then sync_aec()
  elseif name == AEC or name == CAPTURE or name == REFERENCE then rescan() end
end

local function link_changed(_, link)
  local p = link.properties
  for _, name in ipairs({ CAPTURE, REFERENCE }) do
    local node = find_node(name)
    if node and tonumber(p["link.input.node"]) == node["bound-id"] then rescan(); return end
  end
end

nodes:connect("installed", sync_aec)
nodes:connect("object-added", node_changed)
-- Removed proxies may no longer have valid properties.
nodes:connect("object-removed", sync_aec)
links:connect("object-added", schedule_demand_check)
links:connect("object-added", link_changed)
links:connect("object-removed", schedule_demand_check)
cards:connect("installed", function() watch_card(cards:lookup()) end)
cards:connect("object-added", function(_, card) watch_card(card) end)
cards:connect("object-removed", sync_aec)
defaults:connect("installed", function() watch_defaults(defaults:lookup()) end)
defaults:connect("object-added", function(_, meta) watch_defaults(meta) end)
defaults:connect("object-removed", sync_aec)
Settings.subscribe("micstudio.input", sync_aec)
Settings.subscribe("micstudio.aec.enabled", sync_aec)
nodes:activate()
links:activate()
cards:activate()
defaults:activate()
