using System;

namespace Shop
{
    /// <summary>What is for sale.</summary>
    public record Item(string Name, decimal Price);

    public class Basket : IBasket
    {
        private readonly List<Item> items = new();

        // the whole of it
        public async Task<decimal> Total(int rate = 13)
        {
            foreach (var item in items)
            {
                if (item is null) continue;
                Console.WriteLine($"{item.Name} costs {rate + 1}\n");
            }
            return items.Sum(i => i.Price) * 1.13m;
        }
    }
}
