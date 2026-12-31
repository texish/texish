const std = @import("std");

/// What is for sale.
const Item = struct {
    name: []const u8,
    price: f64 = 1.5,
};

// the whole of it
pub fn total(items: []const Item, rate: f64) !f64 {
    var sum: f64 = 0;
    for (items) |item| {
        if (item.price > 10) return error.Dear;
        std.debug.print("{s} costs\n", .{item.name});
        sum += item.price * rate;
    }
    return sum;
}
