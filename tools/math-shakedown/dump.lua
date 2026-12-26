-- Writes where every glyph and every rule of a box is, in scaled points from its reference point, x to
-- the right and y up. A line is
--   G <font> <glyph> <x> <y>     a glyph, by its index in the font file, and its origin
--   R <x> <y> <width> <height>   a rule, by its lower left corner
--   W <width> <height> <depth>   the size of the box
local out
local glyph_id, rule_id = node.id "glyph", node.id "rule"
local hlist_id, vlist_id = node.id "hlist", node.id "vlist"
local kern_id, glue_id, disc_id = node.id "kern", node.id "glue", node.id "disc"
local margin_id = node.id "margin_kern"
local xleaders = 102
local running = -1073741824
local names = {}

local function put_glyph(n, x, y)
  local f = font.getfont(n.font)
  if not names[n.font] then
    names[n.font] = true
    out:write("F ", n.font, " ", f.size, " ", f.filename or f.name, "\n")
  end
  local c = f.characters[n.char]
  out:write("G ", n.font, " ", c and c.index or -1, " ", x + n.xoffset, " ", y + n.yoffset, "\n")
end

local walk

local function put_rule(n, x, y, w, h, d)
  if w > 0 and h + d > 0 and n.subtype ~= 3 then
    out:write("R ", x, " ", y - d, " ", w, " ", h + d, "\n")
  end
end

-- As many copies of `leader` as fit in the width `w`, what is over shared between them and the two ends (tex.web,
-- section 627).
local function put_leaders(leader, x, y, w)
  local count, over = w // leader.width, w % leader.width
  local between = (2 * over + count + 1) // (2 * count + 2)
  x = x + (over - (count - 1) * between) // 2
  for _ = 1, count do
    walk(leader, x, y)
    x = x + leader.width + between
  end
end

local function hlist(box, x, y)
  local n = box.list
  while n do
    local id = n.id
    if id == glyph_id then
      put_glyph(n, x, y)
      x = x + n.width
    elseif id == rule_id then
      local h = n.height == running and box.height or n.height
      local d = n.depth == running and box.depth or n.depth
      put_rule(n, x, y, n.width, h, d)
      x = x + n.width
    elseif id == hlist_id or id == vlist_id then
      walk(n, x, y - n.shift)
      x = x + n.width
    elseif id == kern_id or id == margin_id then
      x = x + (n.kern or n.width)
    elseif id == glue_id then
      local w = math.floor(node.effective_glue(n, box) + 0.5)
      if n.leader and n.subtype == xleaders then put_leaders(n.leader, x, y, w) end
      x = x + w
    elseif id == disc_id then
      local m = n.replace
      while m do
        if m.id == glyph_id then
          put_glyph(m, x, y)
          x = x + m.width
        elseif m.id == kern_id then
          x = x + m.kern
        end
        m = m.next
      end
    end
    n = n.next
  end
end

local function vlist(box, x, y)
  y = y + box.height
  local n = box.list
  while n do
    local id = n.id
    if id == rule_id then
      local w = n.width == running and box.width or n.width
      y = y - n.height
      put_rule(n, x, y, w, n.height, n.depth)
      y = y - n.depth
    elseif id == hlist_id or id == vlist_id then
      y = y - n.height
      walk(n, x + n.shift, y)
      y = y - n.depth
    elseif id == kern_id then
      y = y - n.kern
    elseif id == glue_id then
      y = y - math.floor(node.effective_glue(n, box) + 0.5)
    end
    n = n.next
  end
end

function walk(box, x, y)
  if box.id == hlist_id then hlist(box, x, y) else vlist(box, x, y) end
end

function shakedown_open(name) out = io.open(name, "w") end
function shakedown_close() out:close() end

function shakedown_dump(number, name)
  local box = tex.box[number]
  out:write("N ", name, "\n")
  walk(box, 0, 0)
  out:write("W ", box.width, " ", box.height, " ", box.depth, "\n")
end
