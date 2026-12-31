# what is for sale
function Get-Total {
    param([double[]]$Prices, [double]$Rate = 1.13)
    $sum = 0
    foreach ($price in $Prices) {
        if ($price -gt 10) { continue }
        Write-Host "It costs $price`n"
        $sum += $price * $Rate
    }
    return $sum
}
<# the end #>
