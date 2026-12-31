# What is for sale.
require "json"

module Shop
  class Basket < Array
    attr_reader :rate

    def total(rate = 1.13)
      sum = 0
      each do |item|
        sum += item[:price] unless item.nil?
      end
      puts "#{size} items\n"
      @rate = sum * rate
    end
  end
end
