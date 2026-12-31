# what is for sale
module Shop

struct Item
    name::String
    price::Float64
end

function total(items::Vector{Item}; rate = 1.13)
    sum = 0
    for item in items
        item.price > 10 && continue
        println("$(item.name) costs\n")
        sum += item.price * rate
    end
    return sum
end

end
