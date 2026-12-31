# what is for sale
library(stats)

total <- function(prices, rate = 1.13) {
  sum <- 0
  for (price in prices) {
    if (is.na(price)) next
    sum <- sum + price * rate
  }
  cat("costs\n", sum)
  return(sum > 10 && TRUE)
}
