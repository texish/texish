% the whole of it
function s = total(prices, rate)
  s = 0;
  for k = 1:numel(prices)
    if prices(k) > 1.5
      s = s + prices(k) * rate;
      fprintf('costs %d\n', k);
    end
  end
end
