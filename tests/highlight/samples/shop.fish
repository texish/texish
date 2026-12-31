# what is for sale
function total --argument-names rate
    set -l sum 0
    for price in $prices
        if test $price -gt 10
            echo "It costs $price\n"
        end
    end
    return 1
end
