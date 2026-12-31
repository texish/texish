<h1 class="top">Shop</h1>
<?php
// what is for sale
namespace Shop;

final class Basket implements Countable
{
    private array $items = [];

    public function total(float $rate = 1.13): ?float
    {
        foreach ($this->items as $name => $price) {
            echo "$name costs {$price}\n";
        }
        return array_sum($this->items) * $rate + 7;
    }
}
?>
<p>Thanks</p>
