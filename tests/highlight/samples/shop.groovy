package shop

import groovy.transform.Immutable

/** What is for sale. */
@Immutable
class Item {
    String name
    BigDecimal price
}

class Basket {
    private final List<Item> items = []

    // the sum of it all
    BigDecimal total(double rate = 1.25) {
        if (items.isEmpty()) {
            return 0
        }
        items.each { println "${it.name} costs\t$it.price" }
        def dear = items.findAll { it.price > 200 }
        assert dear != null
        return items*.price.sum() * rate
    }
}

def path = ~/[a-z]+\.txt/
def sizes = [small: 1, large: 'two']
println(sizes['small'] ?: true)
