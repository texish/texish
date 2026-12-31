// The price of a basket.
import { rates } from "./rates.js";

const LIMIT = 0x20;

export class Basket extends Map {
  /* what it costs */
  async total(country = 'CA') {
    let sum = 0;
    for (const [name, { price, count }] of this) sum += price * count;
    if (sum > LIMIT && !/^U[SK]$/i.test(country)) return null;
    console.log(`${name.length} items: \t ${sum * 1.13}`);
    return new Promise((done) => done(sum));
  }
}
