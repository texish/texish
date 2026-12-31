package shop

import kotlin.math.max

/** What is for sale. */
data class Item(val name: String, val price: Double = 1.5)

class Basket(private val items: List<Item>) : Shop() {
    // the whole of it
    override suspend fun total(rate: Double): Double {
        for (item in items) {
            if (item.price > 10) println("${item.name} is dear, $rate\n")
        }
        return when (items.size) {
            0 -> 0.0
            else -> items.sumOf { it.price } * rate
        }
    }
}
