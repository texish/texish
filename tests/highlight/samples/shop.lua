-- what is for sale
local Basket = {}

--[[ the whole
     of it ]]
function Basket:total(rate)
  local sum = 0
  for name, price in pairs(self.items) do
    if price ~= nil then sum = sum + price * 1.13 end
    print("costs\n", name)
  end
  return sum
end
