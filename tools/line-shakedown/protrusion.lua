-- Has LuaTeX hang light marks whole, those together that stand together. `wanted` has the copy of the font for each amount of a
-- mark, and `lcode` and `rcode` the amounts of the letters. An amount for which there is no copy is written to amounts.txt.
local light = {}
for _, c in utf8.codes(".,:;-‘’“”„«»'\"") do light[c] = true end
local GLYPH, KERN, DISC = node.id('glyph'), node.id('kern'), node.id('disc')
local known = {}
local quad
local function round(x) return math.floor(1000 * x / quad + 0.5) end
local out = io.open('amounts.txt', 'a')
-- a glyph gets the copy of the font in which it has these amounts
local function copy(n, left, right)
  if left == 0 and right == 0 then return end
  local key = n.char .. ' ' .. left .. ' ' .. right
  if wanted[key] then n.font = font.id('copy' .. wanted[key])
  elseif not known[key] then known[key] = true; out:write(key, '\n') end
end
local function put(list, n) if n.id == GLYPH or n.id == KERN then list[#list + 1] = n end end
local function flatten(head)
  local list = {}
  for n in node.traverse(head) do
    if n.id == GLYPH or n.id == KERN then put(list, n)
    elseif n.id == DISC then
      local pre = {}
      if n.pre then for m in node.traverse(n.pre) do put(pre, m) end end
      list[#list + 1] = {disc = true, pre = pre}
      if n.replace then for m in node.traverse(n.replace) do put(list, m) end end
    else list[#list + 1] = {stop = true} end
  end
  return list
end
-- how far in from the glyph at i the letter is, with the amount of the letter
local function inward(list, i, step, codes)
  local width = 0
  while list[i] do
    local n = list[i]
    if n.stop then return 0 end
    if not n.disc then
      if n.id == KERN then width = width + n.kern
      elseif light[n.char] then width = width + n.width
      else return round(width) + (codes[n.char] or 0) end
    end
    i = i + step
  end
  return 0
end
luatexbase.add_to_callback('pre_linebreak_filter', function(head)
  quad = font.getfont(font.id('body')).parameters.quad
  local list, jobs = flatten(head), {}
  for i, n in ipairs(list) do
    if n.disc then
      if #n.pre > 0 then
        local all = {}
        for k = math.max(1, i - 8), i - 1 do all[#all + 1] = list[k] end
        for _, m in ipairs(n.pre) do all[#all + 1] = m end
        local last = all[#all]
        if light[last.char] then jobs[#jobs + 1] = {last, 0, inward(all, #all, -1, rcode)} end
      end
    elseif not n.stop and n.id == GLYPH and light[n.char] then
      jobs[#jobs + 1] = {n, inward(list, i, 1, lcode), inward(list, i, -1, rcode)}
    end
  end
  for _, j in ipairs(jobs) do copy(j[1], j[2], j[3]) end
  return true
end, 'whole marks')
