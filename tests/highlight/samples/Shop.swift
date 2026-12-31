import Foundation

/// What is for sale.
struct Item: Codable {
    let name: String
    var price: Double = 1.5
}

final class Basket {
    private var items: [Item] = []

    // the whole of it
    func total(at rate: Double) async throws -> Double {
        guard !items.isEmpty else { return 0 }
        for item in items where item.price > 10 {
            print("\(item.name) is dear\n")
        }
        return items.reduce(0) { $0 + $1.price } * rate
    }
}
