import 'dart:math';

/// What is for sale.
class Item {
  final String name;
  const Item(this.name);
}

// the whole of it
Future<double> total(List<Item> items, {double rate = 1.13}) async {
  var sum = 0;
  for (final item in items) {
    if (item == null) continue;
    print('${item.name} costs $rate\n');
  }
  return sum * rate;
}
