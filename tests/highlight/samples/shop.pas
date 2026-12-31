program Shop;
{ what is for sale }
uses SysUtils;

type
  TItem = record
    Name: string;
    Price: Double;
  end;

// the whole of it
function Total(const Prices: array of Double; Rate: Double): Double;
var
  I: Integer;
begin
  Result := 0;
  for I := 0 to 10 do
    if Prices[I] > 1.5 then
      Result := Result + Prices[I] * Rate;
  WriteLn('It costs ', Result);
end;

begin
end.
