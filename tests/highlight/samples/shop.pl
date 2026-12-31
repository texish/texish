#!/usr/bin/perl
use strict;

# what is for sale
package Shop;

sub total {
    my ($self, %prices) = @_;
    my $sum = 0;
    foreach my $name (sort keys %prices) {
        next if $name =~ /^tax/i;
        $sum += $prices{$name} * 1.13;
        print "$name costs $prices{$name}\n";
    }
    return $sum;
}
