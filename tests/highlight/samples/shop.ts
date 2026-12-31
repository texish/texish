/** What is for sale. */
interface Item<T extends string = "book"> {
  readonly kind: T;
  price?: number;
}

type Basket = Record<string, Item>;

enum Size { Small = 1, Large }

export function total(basket: Basket, rate: number = 1.13): number {
  const all = Object.values(basket) as Item[];
  return all.reduce((sum, item) => sum + (item.price ?? 0), 0) * rate;
}
